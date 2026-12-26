---
author: "reef-pi contributors"
title: Back up and restore
linktitle: Back up and restore
highlight: true
weight: 3
---

A database export is useful but is not a full system image. Rehearse recovery on spare hardware with isolated outputs before any upgrade. This page refers to the published [7.0 RC1](https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1). Real package upgrades and migrations were not validated during the RC1 bench rehearsal.

## Backup checklist

- Record the exact installed application version, package architecture, OS, controller settings, connector assignments and custom driver configuration. Preserve the matching release package and checksums where available.
- In **Configuration → Admin → Database**, choose **Download current database**. This is the database export provided by the RC1 [Admin UI](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/front-end/src/configuration/admin.jsx) and [server handler](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/modules/system/api.go). The handler serves the database file; it does not create a transaction-consistent snapshot of an actively changing database. For a reliable upgrade rehearsal, obtain an offline copy as below.
- For the packaged installation, check the actual service configuration and database path first. The defaults are `/etc/reef-pi/config.yaml` and `/var/lib/reef-pi/reef-pi.db` respectively. On a spare device, ensure safe outputs and stop the service before copying the database. Preserve the entire data directory, configuration, service overrides and other custom files in a secure location. A complete offline boot-media image is preferable for rollback.
- Keep backups encrypted or otherwise access-restricted; a database can contain secrets. Verify files against recorded checksums and retain a versioned copy off the device. Do not upload complete backups to public issue trackers.

## Restore on a spare

1. Start with the matching release on spare hardware, with outputs disconnected. Record a known-good recovery image before attempting changes.
2. In the Admin database section, **Select database backup**, choose the verified matching-version file, and select **Import database**. This replaces the database and restarts the controller through systemd. The RC1 [restore command](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/commands/restore_db.go) attempts to stop the service, rename the old database, install the new one and restart. Any of these steps can fail. Do not rely on a successful UI response as proof of completed recovery.
3. Confirm service status and logs, then sign in using the restored credentials. Check controller settings, enabled modules, equipment/connector mappings, timers/macros, sensor calibration/history and alerts. On the spare, measure dummy output state and check power-cycle recovery.
4. If anything fails, keep equipment isolated and use the separately verified original media/image to recover. Do not open a migrated database on an older version simply because the package can be downgraded.

See the [upgrade and rollback guide](/additional-documentation/upgrade/) and [troubleshooting](/guides/troubleshooting/) for collecting redacted evidence.
