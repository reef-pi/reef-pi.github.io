"""Check every generated HTML page for internal links, assets and fragments.

Run against minified Hugo output. External resources are not fetched.
"""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import urljoin, urlsplit, unquote

BASE = 'https://reef-pi.github.io/'
HOST = urlsplit(BASE).hostname


class Page(HTMLParser):
    def __init__(self, file):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.ids = Counter()
        self.images_without_alt = []
        self.lang = None
        self.main_count = 0
        self.h1_count = 0
        self.skip_main = False
        self.navs_without_label = 0
        self.unlabelled_buttons = 0
        self.bad_nav_li = 0
        self.aria_controls = []
        self.icon_links_without_label = 0
        self._links = []
        self._tag_stack = []
        self.feed(file.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('aria-controls'):
            self.aria_controls.extend(attrs['aria-controls'].split())
        if tag == 'html':
            self.lang = attrs.get('lang')
        if tag == 'main':
            self.main_count += 1
        if tag == 'h1':
            self.h1_count += 1
        if tag == 'nav' and not attrs.get('aria-label'):
            self.navs_without_label += 1
        if tag == 'button' and 'navbar-toggler' in attrs.get('class', '') and not attrs.get('aria-label'):
            self.unlabelled_buttons += 1
        if tag == 'a':
            self._links.append({'name': bool(attrs.get('aria-label')), 'icon': False})
        if tag == 'i' and self._links:
            self._links[-1]['icon'] = True
        if tag == 'img' and self._links and attrs.get('alt'):
            self._links[-1]['name'] = True
        if tag == 'img' and 'alt' not in attrs:
            self.images_without_alt.append(attrs.get('src', '(no src)'))
        if tag == 'li' and self._tag_stack and self._tag_stack[-1] == 'li':
            self.bad_nav_li += 1
        if attrs.get('id'):
            self.ids[attrs['id']] += 1
        if tag == 'a' and attrs.get('name'):
            self.ids[attrs['name']] += 1
        if tag == 'a' and attrs.get('href') == '#main-content':
            self.skip_main = True
        for attr in ('href', 'src', 'poster', 'data'):
            if attrs.get(attr):
                self.links.append((attr, attrs[attr]))
        if attrs.get('srcset'):
            # Standard comma-separated image candidates; data URIs are not used in site templates.
            self.links += [('srcset', item.strip().split()[0]) for item in attrs['srcset'].split(',') if item.strip()]
        if tag == 'meta' and attrs.get('http-equiv', '').lower() == 'refresh':
            match = re.match(r'\s*\d+;\s*url\s*=\s*(.*)', attrs.get('content', ''), re.I)
            if match:
                self.links.append(('refresh', match[1]))
        if tag not in {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}:
            self._tag_stack.append(tag)

    def handle_data(self, data):
        if self._links and data.strip():
            self._links[-1]['name'] = True

    def handle_endtag(self, tag):
        if tag == 'a' and self._links:
            link = self._links.pop()
            if link['icon'] and not link['name']:
                self.icon_links_without_label += 1
        if tag in self._tag_stack:
            # HTML minifier may omit optional end tags; pop through the last matching tag.
            while self._tag_stack.pop() != tag:
                pass


def page_url(path):
    name = path.as_posix()
    return BASE + (name[:-len('index.html')] if name.endswith('index.html') else name)


def target_path(url, root):
    path = unquote(url.path).lstrip('/')
    item = root / path
    if item.is_dir():
        item = item / 'index.html'
    return item


def main(root):
    errors = []
    pages = {file.relative_to(root): Page(file) for file in sorted(root.rglob('*.html'))}
    inspected = 0
    external = 0
    for rel, page in pages.items():
        # Hugo redirect stub has no page content. The legacy ReDoc HTML is a static,
        # historical JS-generated reference; validate its local links, not its DOM semantics.
        redirect = any(attr == 'refresh' for attr, _ in page.links)
        if not redirect and rel.as_posix() != 'api.html':
            expected_lang = 'es-es' if rel.parts[0] == 'es-es' else 'en-us'
            if page.lang != expected_lang:
                errors.append(f'{rel}: language {page.lang!r}, expected {expected_lang}')
            if page.main_count != 1:
                errors.append(f'{rel}: expected one main landmark, got {page.main_count}')
            if page.h1_count != 1:
                errors.append(f'{rel}: expected one H1, got {page.h1_count}')
            if not page.skip_main:
                errors.append(f'{rel}: missing skip link')
            if page.navs_without_label or page.unlabelled_buttons or page.bad_nav_li or page.icon_links_without_label:
                errors.append(f'{rel}: unlabeled nav/menu or directly nested list item')
            for control in page.aria_controls:
                if control not in page.ids:
                    errors.append(f'{rel}: unresolved aria-controls target {control}')
            for image in page.images_without_alt:
                errors.append(f'{rel}: missing image alt: {image}')
            for id_, count in page.ids.items():
                if count > 1:
                    errors.append(f'{rel}: duplicate id/name: {id_}')
        for attr, link in page.links:
            if not link or link.startswith(('mailto:', 'tel:', 'data:', 'javascript:')):
                continue
            url = urlsplit(urljoin(page_url(rel), link))
            if url.hostname != HOST:
                external += 1
                continue
            inspected += 1
            item = target_path(url, root)
            if not item.is_file():
                errors.append(f'{rel}: broken {attr} {link}')
            elif url.fragment and item.suffix == '.html':
                target_rel = item.relative_to(root)
                target = pages.get(target_rel)
                if target and unquote(url.fragment) not in target.ids:
                    errors.append(f'{rel}: broken fragment {link}')
    for css in root.rglob('*.css'):
        for match in re.finditer(r'url\(\s*([\'"]?)(.*?)\1\s*\)', css.read_text(), re.I):
            link = match[2]
            if not link or link.startswith(('data:', '#')):
                continue
            url = urlsplit(urljoin(BASE + css.relative_to(root).as_posix(), link))
            if url.hostname == HOST:
                inspected += 1
                if not target_path(url, root).is_file():
                    errors.append(f'{css.relative_to(root)}: broken CSS asset {link}')
            else:
                external += 1
    print(f'Checked {len(pages)} HTML pages, {inspected} local references; {external} external references not fetched')
    for error in errors:
        print(error)
    if errors:
        print(f'{len(errors)} failures')
        return 1
    print('Full local reference and basic page semantics checks passed')
    return 0


if __name__ == '__main__':
    sys.exit(main(Path(sys.argv[1]).resolve()))
