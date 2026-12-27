"""Release navigation regression checks against Hugo output (stdlib only)."""
import sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.feed(path.read_text())
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ('href', 'src') and value:
                self.links.append(value)

root = Path(sys.argv[1])
paths = ['index.html', 'es-es/index.html', 'guides/install/index.html',
         'additional-documentation/upgrade/index.html', 'additional-documentation/headless/index.html',
         'additional-documentation/open-api/index.html', 'additional-documentation/api/index.html',
         'build-guides/telemetry/index.html']
for path in paths:
    assert (root / path).is_file(), f'Missing generated route: {path}'
for path in paths[:2]:
    page = Page(root / path)
    prefix = '/es-es' if path.startswith('es-es/') else ''
    assert prefix + '/guides/' in page.links, path
    assert prefix + '/additional-documentation/' in page.links, path
    assert prefix + '/guides/install/' in page.links, path
    assert '/additional-documentation/open-api/' in page.links, path
    assert 'https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1' in page.links, path
    assert 'https://github.com/reef-pi/reef-pi/releases/tag/6.0' in page.links, path
for path in paths[:6]:
    for link in Page(root / path).links:
        target = urlsplit(link)
        if not target.scheme and not target.netloc and target.path.startswith('/'):
            file = root / target.path.lstrip('/')
            assert file.is_file() or (file / 'index.html').is_file(), f'{path}: {link}'
for alias, expected in [(paths[6], '/additional-documentation/open-api/'), (paths[7], '/additional-documentation/telemetry/')]:
    assert 'https://reef-pi.github.io' + expected in Page(root / alias).links, alias
api = (root / paths[5]).read_text()
assert 'master/swagger.json' not in api
assert '/assets/api.html' in api
install = (root / paths[2]).read_text()
for suffix in ('pi0.deb', 'pi3.deb', 'piarm64.deb', 'x86.deb', 'SHA256SUMS'):
    assert suffix in install, suffix
for path, fragments in {
    'guides/automation/index.html': ['One-shot pump timeout', 'Zero disables', 'independent', 'no-op', 'not a rollback'],
    'additional-documentation/safety/index.html': ['low-voltage', 'independent', '7.0 RC1'],
    'guides/troubleshooting/index.html': ['reef-pi -version', 'reef-pi db', 'backup'],
    'additional-documentation/backup/index.html': ['Download', 'restore', 'spare'],
}.items():
    file = root / path
    assert file.is_file(), f'Missing safety/automation route: {path}'
    for fragment in fragments:
        assert fragment.lower() in file.read_text().lower(), f'{path}: {fragment}'
    for link in Page(file).links:
        target = urlsplit(link)
        if not target.scheme and not target.netloc and target.path.startswith('/'):
            file_target = root / target.path.lstrip('/')
            assert file_target.is_file() or (file_target / 'index.html').is_file(), f'{path}: {link}'
assert 'rm -rf /var/lib/reef-pi/reef-pi.db' not in (root / 'guides/troubleshooting/index.html').read_text()
quickstart = root / 'guides/quickstart/index.html'
assert quickstart.is_file(), 'Missing RC1 UI quick-start'
quick = quickstart.read_text()
for text in ('Reef Tank', 'not included in RC1', 'Reset dashboard config', 'does not reset the server-saved chart grid', 'Unassigned (Blank)', 'Earlier development screenshots', 'Equipment', 'Temperatures', 'Lights', 'Dosers', 'pH', 'Camera', 'libcamera-jpeg', 'ATO'):
    assert text.lower() in quick.lower(), text
for link in Page(quickstart).links:
    target = urlsplit(link)
    if not target.scheme and not target.netloc and target.path.startswith('/'):
        file = root / target.path.lstrip('/')
        assert file.is_file() or (file / 'index.html').is_file(), f'quickstart: {link}'
    if target.path.endswith('.png') and not target.path.startswith('/img/'):  # site icons in <head> are not screenshots
        assert target.path.startswith('/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/'), link
assert '/guides/quickstart/' in Page(root / 'index.html').links
assert '/es-es/guides/quickstart/' in Page(root / 'es-es/index.html').links
for path, fragments in {
    'additional-documentation/drivers/index.html': ['gpiochip0', '/dev/i2c-1', 'pwmchip0', 'PCA9685', 'ds18b20', 'esphome', 'wled', 'tasmota-http', 'flowmeter', 'not registered'],
    'additional-documentation/telemetry/index.html': ['/x/metrics', 'Enable Prometheus', 'system_cpu_temp', 'producer freshness', 'Enable profiling', '/debug/pprof/', 'not authenticated'],
    'additional-documentation/open-api/index.html': ['OpenAPI 3.0.3', 'same-origin', '/api/equipment', '/assets/openapi.yaml'],
    'additional-documentation/development/index.html': ['1.26.2', '22.12', 'npm ci', 'make api-doc', 'make smoke', 'DEV_MODE', '0.0.0.0:8080'],
}.items():
    file = root / path
    assert file.is_file(), f'Missing driver/observability route: {path}'
    for frag in fragments:
        assert frag.lower() in file.read_text().lower(), f'{path}: {frag}'
    for link in Page(file).links:
        target = urlsplit(link)
        if not target.scheme and not target.netloc and target.path.startswith('/'):
            file_target = root / target.path.lstrip('/')
            assert file_target.is_file() or (file_target / 'index.html').is_file(), f'{path}: {link}'
for route, english, phrase in [
    ('guides/install', 'guides/install', 'versión candidata'),
    ('guides/quickstart', 'guides/quickstart', 'no están incluidos en rc1'),
    ('additional-documentation/upgrade', 'additional-documentation/upgrade', 'controlador de repuesto'),
    ('additional-documentation/safety', 'additional-documentation/safety', 'corte de alimentación independiente'),
    ('additional-documentation/telemetry', 'additional-documentation/telemetry', 'no exige autenticación'),
]:
    translation = root / 'es-es' / route / 'index.html'
    assert translation.is_file(), route
    assert '/' + english + '/' in Page(translation).links, route
    assert phrase in translation.read_text().lower(), route
# The web UI's fatal error screen links the old troubleshooting address.
old_trouble = root / 'additional-documentation/troubleshooting/index.html'
assert old_trouble.is_file(), 'Missing alias for /additional-documentation/troubleshooting/'
assert 'https://reef-pi.github.io/guides/troubleshooting/' in Page(old_trouble).links
# iOS app page, linked from both home pages.
for home, route in (('index.html', '/guides/ios/'), ('es-es/index.html', '/es-es/guides/ios/')):
    assert route in Page(root / home).links, home
ios = (root / 'guides/ios/index.html').read_text()
for text in ('Local Network', 'server.crt', 'reef-pi/reef-pi-iOS', 'not in the App Store'):
    assert text in ios, text
# The seven build guides, published from reef-pi docs/guides (issue #54).
for slug in ('setup', 'power', 'temperature', 'ato', 'lighting', 'ph', 'doser'):
    page = root / 'guides' / slug / 'index.html'
    assert page.is_file(), f'Missing build guide: {slug}'
    html = page.read_text()
    assert 'refreshed for reef-pi 7.0' in html and 'Changes for 7.0' not in html, slug
    assert any((root / 'guides' / slug / 'images').glob('*.png')), f'{slug}: screenshots missing'
    assert '/guides/' + slug + '/' in Page(root / 'index.html').links or slug == 'setup', slug
assert 'reef-pi-4.3' not in (root / 'guides/setup/index.html').read_text()
print('Release navigation, package/API, safety, UI, drivers, observability and Spanish summary checks passed')
