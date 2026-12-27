---
author: "Ranjib Dey"
date: 2017-07-21
linktitle: Troubleshooting
title: Troubleshooting
highlight: true
weight: 12
aliases:
- /additional-documentation/troubleshooting/
keywords:
- reef-pi
- reef tank
- controller
- raspberry pi
- coral
---

If a controller is behaving unexpectedly, protect livestock first and isolate equipment safely. Use a spare with inert outputs when reproducing bugs. See [safety and bench testing](/additional-documentation/safety/). Do not wipe a database to diagnose a fault.

## Identify the build and service health

```sh
reef-pi -version
dpkg-query -W reef-pi
dpkg --print-architecture
uname -m
cat /etc/os-release
systemctl status reef-pi.service
sudo journalctl -u reef-pi.service -n 100 --no-pager
systemctl cat reef-pi.service
timedatectl status
```

Check that the package matches the installed OS architecture, and that the system clock and time zone match the intended schedule. If startup fails after changing the OS or package, retain logs and use the [installation](/guides/install/) and [upgrade](/additional-documentation/upgrade/) guides. For remote access issues, use the [headless guide](/additional-documentation/headless/) and a local console as fallback.

## Check control and telemetry

Review actual connector assignments, capability settings, driver availability and sensor readings. Development mode can substitute simulated behavior; successful simulation is not proof of physical device control. Do not arbitrarily enable interfaces or toggle unfamiliar outputs. Magnitudes and polarity must match the actual device. An independent safe measurement is necessary to prove OFF. Verify the freshwater or marine controller's settings after every update.

For timers/macros and ATO use the [automation guide](/guides/automation/); inspect log errors and clock settings before changing schedules. For telemetry see [telemetry background](/additional-documentation/telemetry/) and the installed version's actual settings. An API response or displayed value is not an independent measurement.

## Database diagnostics

First make a [verified backup](/additional-documentation/backup/). The [RC1 db command](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/commands/db.go) bypasses the controller layer and must not be run against a live database. Use the matching version, a spare isolated controller that is stopped and a separate disposable copy of the database. Begin with read-only introspection:

```sh
reef-pi db --help
reef-pi db -store /path/to/disposable-copy.db buckets
```

Use the actual bucket names returned by that command. Do not post raw database entries: they can reveal credentials/settings. Direct updates or deletes bypass normal validation, so do not use them as routine maintenance. Restore a known-good backup or offline image if repair fails.

For API diagnosis, follow the [version-matched API guide](/additional-documentation/open-api/) on a trusted network. Avoid plaintext credentials in shell history and never publish session cookies.

## Report a reproducible problem

Include the exact build, board and OS, package architecture, connector type, expected vs actual behavior, timestamp and minimal reproduction on a spare, plus redacted logs. For safety issues include independently measured output state and timing, not just UI screenshots. Do not include private backups, passwords, tokens or network credentials.

Report software issues at [reef-pi/reef-pi](https://github.com/reef-pi/reef-pi/issues) or discuss them in the [reef2reef community thread](https://www.reef2reef.com/threads/reef-pi-an-open-source-raspberry-pi-based-reef-tank-controller.289256).
