---
author: "reef-pi contributors"
title: Installation and downloads
linktitle: Installation
highlight: true
weight: 2
---

## Choose a release

The [6.0 release](https://github.com/reef-pi/reef-pi/releases/tag/6.0) is the latest stable release at the time of this update. [7.0 RC1](https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1) is a **release candidate for bench testing, not an upgrade recommendation for a live aquarium**. See the [release notes](https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1) for the new UI, drivers, automation, and known gaps. Use a spare controller with inert test outputs.

If you already run reef-pi, read the [upgrade and rollback guide](/additional-documentation/upgrade/) first.

## Prepare Raspberry Pi OS

1. Use [Raspberry Pi Imager](https://www.raspberrypi.com/software/) and choose your exact board and a compatible Raspberry Pi OS Lite image. Flash a spare card; imaging erases it.
2. In Imager's customization settings, choose a hostname, a unique username and password, your Wi-Fi details if needed, locale/time zone, and enable SSH with your public key if using headless setup. See [Raspberry Pi's official configuration documentation](https://www.raspberrypi.com/documentation/computers/getting-started.html) and our [headless guide](/additional-documentation/headless/).
3. Boot with a suitable power supply and connect locally or over SSH. Confirm the hostname/host key before authenticating. Install package updates using `sudo apt update` and `sudo apt upgrade`, then reboot if required.
4. In `sudo raspi-config`, enable only interfaces required for your hardware, following the [official configuration documentation](https://www.raspberrypi.com/documentation/computers/configuration.html). For example, enable I²C for I²C peripherals and 1-Wire for compatible temperature probes. Check wiring and voltage before powering any peripherals.

## Select the package

Check the **installed OS** (not just the board marketing name):

```sh
dpkg --print-architecture
uname -m
cat /etc/os-release
```

The two 32-bit ARM packages both report `armhf`; the board's CPU generation matters. Use this table for **7.0 RC1**. The stable 6.0 release has a different set of assets; use its own release page.

| Download | OS architecture / CPU | RC1 evidence |
| --- | --- | --- |
| [pi0.deb](https://github.com/reef-pi/reef-pi/releases/download/7.0-rc1/reef-pi-7.0-rc1-pi0.deb) | armhf, ARMv6 (original Pi Zero / Zero W, 32-bit) | Pi Zero W / Trixie package and UI smoke |
| [pi3.deb](https://github.com/reef-pi/reef-pi/releases/download/7.0-rc1/reef-pi-7.0-rc1-pi3.deb) | armhf, ARMv7 or compatible newer CPU, 32-bit | Cross-build, metadata and upgrade dry run only |
| [piarm64.deb](https://github.com/reef-pi/reef-pi/releases/download/7.0-rc1/reef-pi-7.0-rc1-piarm64.deb) | arm64, 64-bit Pi OS on compatible boards | Pi 3 A+ / Trixie package and UI smoke |
| [x86.deb](https://github.com/reef-pi/reef-pi/releases/download/7.0-rc1/reef-pi-7.0-rc1-x86.deb) | amd64, x86-64 Debian/Ubuntu | Linux workstation package and browser smoke |

Exact candidate tests used extracted packages and separate scratch databases. On-device Bullseye Pi 3 B, Pi 4/5 hardware qualification, real upgrade scripts/migrations, physical pump/PWM safety and unattended top-off were not established by the published RC1 rehearsal. Later commits are not part of RC1.

## Download, verify and install

Download your selected package and the [matching SHA256SUMS](https://github.com/reef-pi/reef-pi/releases/download/7.0-rc1/SHA256SUMS) from the same release. For example, on a 64-bit Pi OS **bench controller**:

```sh
pkg=reef-pi-7.0-rc1-piarm64.deb
base=https://github.com/reef-pi/reef-pi/releases/download/7.0-rc1
curl -fLO "$base/$pkg"
curl -fLO "$base/SHA256SUMS"
grep -F "  $pkg" SHA256SUMS | sha256sum -c -
dpkg-deb -f "$pkg" Package Version Architecture
```

Proceed only if the checksum reports OK and the metadata matches your intended machine. RC1's Debian version is `7.0~rc1`. For a **fresh** bench installation, install the verified package:

```sh
sudo apt install "./$pkg"
sudo systemctl enable --now reef-pi.service
sudo systemctl status reef-pi.service
sudo journalctl -u reef-pi.service -n 50 --no-pager
```

Open the controller's local network address in a browser, for example `http://raspberrypi.local/`. Packaged reef-pi listens on port 80, so no port number is needed; if you changed the address in settings, check the service logs. Sign in with user name `reef-pi` and password `reef-pi`, then change them in **Configuration → Authentication** straight away. If you lose the password, reset it from the Pi with the [command line](/additional-documentation/cli/#forgotten-password). Do not expose reef-pi directly to the public internet; see [remote access](/additional-documentation/remote/). Check the controller settings, system time and enabled modules before wiring outputs. Follow the [7.0 RC1 UI quick-start](/guides/quickstart/) to configure them and understand the candidate’s branding limitations. The [build guides](/guides/intro/) include physical build examples, many from earlier versions.

Validate timers, sensors, output OFF state, fault behavior and restart behavior with safe dummy loads before connecting anything that can affect livestock. See [safety and bench validation](/additional-documentation/safety/), [automation and ATO](/guides/automation/), and [troubleshooting](/guides/troubleshooting/).
