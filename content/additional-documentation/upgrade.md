---
author: "Ranjib Dey"
date: 2017-07-21
linktitle: upgrade
title: Upgrade and rollback
highlight: true
weight: 2
---

## Before upgrading

[7.0 RC1](https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1) is for bench evaluation. Keep your working aquarium controller on its known-good release until you have proven the upgrade and rollback on spare hardware. The published RC1 tests did not exercise a live 6.0-to-7.0 upgrade or unattended physical top-off.

- Arrange independent aquarium care. Disconnect or isolate actuators on the test controller; stopping an application does not itself prove that physical equipment is OFF.
- Record the installed package and OS architecture with `dpkg-query -W reef-pi` and `dpkg --print-architecture`. Record custom service overrides, network settings and peripherals.
- On a spare controller, stop reef-pi before copying its database. RC1's packaged service reads `/etc/reef-pi/config.yaml`, which defaults to database `/var/lib/reef-pi/reef-pi.db`. Verify your actual paths and any overrides first. Preserve the configuration and entire data directory securely, with restrictive permissions; the database may contain credentials. Follow the [backup guide](/additional-documentation/backup/).
- Keep the original working boot media intact or make and verify an offline image of it. Rehearse restoring that image on spare media. The original boot media and a verified image are safer rollback options than attempting an in-place package downgrade after migration.
- Do not change major Raspberry Pi OS version and reef-pi version in the same experiment.

## Rehearse the upgrade on a spare controller

1. Start the spare with a copy of the previous controller's configuration and data; keep hardware outputs safely isolated. Test the original version first.
2. Select and verify the candidate package for the spare's installed architecture using the [installation and download guide](/guides/install/).
3. Stop the service, confirm the test outputs are safe, and install the verified local Debian package using the guide. Package scripts may start the service during installation; the spare must remain isolated.
4. Confirm service health and the installed version:

```sh
dpkg-query -W reef-pi
sudo systemctl status reef-pi.service
sudo journalctl -u reef-pi.service -n 100 --no-pager
```

The candidate's Debian version is `7.0~rc1` (Git tag `7.0-rc1`), which sorts after `6.0` and before final `7.0`. If a custom build sorts higher, do not force a downgrade. Investigate version ordering first.

5. Refresh the browser (including cached assets). Verify saved equipment, connector assignments, timer schedules, macros, sensors, calibration, alerts, dashboard, and telemetry. Test output shutdown and restart with independent measurements on inert loads, including failure and timeout cases.
6. If a check fails, stop the candidate and record the version, board, OS, redacted logs and exact reproduction. Do not reconnect live equipment.

## In-app software update

**Configuration → Admin → Software update** (and `reef-pi install -version V` on the command line) installs a release by its version name, for example `7.0-rc1`. It is quick, but it skips every check on this page:

- It downloads the package from GitHub releases and installs it without checking a checksum.
- It takes no backup of the database or configuration.
- It stops the service, runs `dpkg -i` and starts the service again. If the install fails, the service can be left stopped; start it with `sudo systemctl start reef-pi.service`.
- It picks the package from the Pi's architecture: Pi Zero/1 (`armv6`), 32-bit Pi (`pi3`) or 64-bit Pi OS (`piarm64`). It has no case for x86 machines, which get the Pi package and fail to install it.

Use it only on a spare controller, after a [backup](/additional-documentation/backup/). For a working aquarium, use the manual steps above.

## Rollback

Power off the spare safely, replace its candidate boot media with the known-good original or verified offline image, and boot with outputs still disconnected. Confirm the original service, database and settings work, then repeat the relevant physical safety checks. Never open a migrated database with an older version merely because a package downgrade succeeds. Retain the failed candidate data for debugging, separately and securely.

Report findings on the [reef-pi issue tracker](https://github.com/reef-pi/reef-pi/issues). Do not post private backups, passwords or network credentials.
