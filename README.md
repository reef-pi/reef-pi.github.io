# reef-pi website

Official documentation at [reef-pi.github.io](https://reef-pi.github.io/). The site uses Hugo and GitHub Pages.

## Development

Reproduce the current website CI toolchain, **Hugo 0.74.2**, the hugo-sustain theme tag 1.1 (verified commit below), Git and Python 3 (standard library only for checks). Install Hugo from its [release page](https://github.com/gohugoio/hugo/releases/tag/v0.74.2).

```sh
git clone https://github.com/reef-pi/reef-pi.github.io.git
cd reef-pi.github.io
git clone -b 1.1 --depth 1 https://github.com/nurlansu/hugo-sustain.git themes/hugo-sustain
test "$(git -C themes/hugo-sustain rev-parse HEAD)" = b93a61f503c6ba33f7719ea5fa43430d3335d2e4
hugo version
hugo --minify
python3 tests/check-release-docs.py public
python3 tests/check-site.py public
```

The first test checks the release-specific user navigation and key guidance; the second crawls generated HTML links, local assets, fragments, and CSS URLs. It also checks basic document landmarks, heading count, keyboard skip navigation, nav/menu labels, duplicate IDs, and image alternate text. External URLs are not fetched. Hugo redirect stub pages and the static historical ReDoc reference are exempt from modern document landmark checks; their local references are still checked. This is not a full WCAG audit or interactive browser test.

Run `hugo server` to preview the site on your computer at http://localhost:1313/ (do not expose the development server publicly). Make documentation changes on a topic branch and open a PR against the repository. PR validation runs with read-only repository permissions and does not deploy. The existing GitHub Pages deployment remains restricted to pushes to master; it builds and validates before publishing. Do not merge documentation that claims unreleased functionality is already part of a published release.

English is the main detailed documentation. Spanish pages can be shorter translated summaries if they link to the equivalent English guide, mark untranslated detailed sections clearly, and preserve safety warnings. Verify both language landing pages and navigation. Do not publish private screenshots or credentials. Use version-matched source and label earlier development screenshots explicitly.

Happy reefing!
