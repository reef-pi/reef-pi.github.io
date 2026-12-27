---
author: "Ranjib Dey"
date: 2017-07-20
linktitle: devenvironment
title: Development environment
highlight: true
weight: 7
---

reef-pi uses Go modules, React and Vite. These commands describe the exact [7.0 RC1 source](https://github.com/reef-pi/reef-pi/tree/7.0-rc1); check your branch's toolchain files and CI if working on newer code. The published candidate's workstation/browser and architecture-package tests are described in its [release notes](https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1). This website update did not rebuild or retest the Go release.

## Toolchains

Use a disposable Linux development environment (the candidate CI uses Ubuntu), not an installed aquarium host. The Go module declares 1.26.0; reproduce CI with **Go 1.26.2**. CI uses Node 22; the locked Vite and Redocly packages require Node 22.12 or newer within that line (and npm 10+ for Redocly). Install from official [Go](https://go.dev/doc/install) and [Node.js](https://nodejs.org/en/download) sources and check your versions. No GOPATH checkout or Yarn install is required.

```sh
git clone --branch 7.0-rc1 https://github.com/reef-pi/reef-pi.git reef-pi-rc1
cd reef-pi-rc1
git rev-parse HEAD
go version
node --version
npm --version
```

Expected commit: `688e7ab67da028a31125db47e10d9e0980f522ad`. Record it and the actual toolchain versions when reproducing a problem. Relevant files: [go.mod](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/go.mod), [package-lock.json](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/package-lock.json), [Go CI](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/.github/workflows/go.yml), [frontend checks](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/.github/workflows/frontend-checks.yml).

## Build and run locally

```sh
npm ci
make go
make ui
make api-doc
```

This builds `bin/reef-pi`, the Vite UI in `ui/` and the version-matched API specification in `ui/assets/`. The go module checksums and npm lockfile are the dependency inputs. See the [Makefile](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/Makefile).

On a new isolated disposable checkout with no real hardware, database or sensitive network access, use:

```sh
make start-dev
```

Open http://127.0.0.1:8080/ from that environment and use development data only. **Warning:** although the browser uses loopback, RC1's `DEV_MODE=1` startup initializes a new database with `0.0.0.0:8080`, not a loopback-only listener. Use a private isolated VM/container or enforced firewall/access rules before starting it. The default database path for this invocation is `reef-pi.db` in the checkout, not the package service path. Never copy a production database into this development environment or connect actual peripherals/network drivers. Dev Mode replaces native pins/PWM and I²C with test paths; other configured drivers can still make real network calls. See [development startup settings](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/daemon/settings.go) and [daemon config](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/daemon/config.go). Stop the development process when done.

For a live UI build watcher, use `make ui-dev` in a separate terminal inside the same isolated checkout. It rebuilds the Vite assets, not the Go binary.

## Contributing to main

New work goes to the `main` branch, which may be ahead of RC1. Before you open a pull request:

- Create a feature branch first; never commit to `main` directly. Keep to one pull request per issue.
- Follow the repository's own rules in [CLAUDE.md](https://github.com/reef-pi/reef-pi/blob/main/CLAUDE.md) and [AGENTS.md](https://github.com/reef-pi/reef-pi/blob/main/AGENTS.md). UI work uses the design tokens in `front-end/assets/sass/_tokens.scss` (mirrored in `front-end/design-system/colors_and_type.css`): no raw hex colours in new code, use `var(--reefpi-*)`.
- Run the checks CI runs on main. CI uses the newest Go 1.26 release and Node 22:

```sh
make lint-check                      # gofmt and goimports (go install golang.org/x/tools/cmd/goimports@v0.31.0)
make test                            # Go tests with the race detector
npm run sass-lint
npm run token-diff                   # design tokens match the design system
npm run contrast-check
npm run bootstrap-class-check
npm run js-lint
npm run jest
npm run translations:chk             # every string is in every translation file
```

[CI reproduction notes](https://github.com/reef-pi/reef-pi/blob/main/docs/ci-reproduction.md) explain how to match CI more closely.

## Tests and review

A focused change should include a regression test, locked dependency builds, appropriate API/UI verification and a PR. Reproduce the relevant subset of CI:

```sh
make test
go vet ./...
npm run js-lint
npm run jest -- --runInBand
make check-spec
npx playwright install --with-deps chromium
make smoke
```

The Playwright installer may need OS dependencies; set them up only on the disposable environment. Playwright's web server starts a dev controller and may reuse a running server outside CI; ensure the only process/DB on port 8080 belongs to this fixture. Do not run these tests against real aquarium services. Additional targets include `make race`, `make coverage`, `make integration-smoke`, and `make a11y`. See the [browser config](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/playwright.config.js) and [integration CI workflow](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/.github/workflows/integration-smoke.yml).

For API changes, edit `openapi/openapi.yaml` and use `make spec` to regenerate bindings, `make lint-spec` to lint, and `make check-spec` to verify generated files match source. Review any generated diffs before committing. The `make clean` target recursively deletes database, certificate and key files in the checkout; use only in throwaway work directories after verifying that nothing valuable is there.

For screenshot updates, `make guide-screenshots GUIDE=3` exercises the synthetic guide fixture for the temperature guide; use the correct release checkout and review the resulting screenshot content. See [guide regeneration](https://github.com/reef-pi/reef-pi/tree/7.0-rc1/docs/guides).

For physical tests, use [driver inventory](/additional-documentation/drivers/) and the [bench safety matrix](/additional-documentation/safety/). A cross-build, UI smoke test or mock driver cannot prove actual GPIO/PWM/I²C behavior. See the [package workflow](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/.github/workflows/deb.yml) for architecture build inputs and package verification; do not treat arbitrary locally built packages as a published release. Document the source commit, package architecture, OS/kernel and precise acceptance evidence.
