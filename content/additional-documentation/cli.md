---
author: "reef-pi contributors"
date: 2026-12-27
linktitle: command line
title: Command line
highlight: true
weight: 9
---

The `reef-pi` program has a few commands besides the controller itself. Packaged installs put it at `/usr/bin/reef-pi`, run the controller as `reef-pi.service`, and keep their settings in `/etc/reef-pi/config.yaml`, with the database at `/var/lib/reef-pi/reef-pi.db`.

Every command that opens the database needs the controller stopped first, because only one program can hold the database at a time:

```sh
sudo systemctl stop reef-pi.service
# run the command
sudo systemctl start reef-pi.service
```

| Command | What it does |
|---|---|
| `reef-pi -version` | Prints the installed version. |
| `reef-pi daemon -config FILE` | Runs the controller. This is what the service runs. |
| `reef-pi reset-password -user U -password P -config FILE` | Sets the web sign-in user name and password. |
| `reef-pi db SUB-COMMAND` | Reads and changes objects in the database, for troubleshooting. |
| `reef-pi restore-db` | Swaps in a database you imported, keeping the old one. |
| `reef-pi install -version V` | Downloads and installs another release. |

Add `-h` after a command to see its options.

## Forgotten password

A new install signs in with user name `reef-pi` and password `reef-pi`. Change them in **Configuration → Authentication** after the first sign-in.

If you can't sign in, set new ones from a shell on the Pi:

```sh
sudo systemctl stop reef-pi.service
sudo reef-pi reset-password -user NEW_USER -password 'NEW_PASSWORD' -config /etc/reef-pi/config.yaml
sudo systemctl start reef-pi.service
```

Always pass `-config /etc/reef-pi/config.yaml`. Without it, the command opens or creates `reef-pi.db` in the current folder, not the controller's database, and your sign-in doesn't change. The password ends up in your shell history, so clear it afterwards (`history -d` or a new shell session) if others use the Pi.

## Database tool

`reef-pi db` lists and edits objects bucket by bucket. It works on `/var/lib/reef-pi/reef-pi.db` unless you pass `-store FILE`. Put options such as `-store` and `-input` before the sub-command: the tool ignores options that come after it, although its own help text shows them there. Work on a copy when you can, as the [troubleshooting guide](/guides/troubleshooting/) shows.

```sh
reef-pi db buckets                                  # list buckets
reef-pi db list atos                                # list items in a bucket
reef-pi db show atos 1                              # show one item
reef-pi db -input ato.json update atos 1            # replace an item from a JSON file
reef-pi db delete atos 1                            # delete an item
```

Changes take effect when the controller starts again. Take a [backup](/additional-documentation/backup/) before editing.

## Restore a database

`reef-pi restore-db` installs a database that was imported from **Configuration → Admin → Database**. It stops the service, renames the current database to `/var/lib/reef-pi/reef-pi.db.old`, moves `/var/lib/reef-pi/reef-pi.db.new` into place and starts the service again. If the swap fails, it puts the old database back. The previous database stays at `reef-pi.db.old` until the next restore, which is useful for rolling back. Use `-current`, `-backup` and `-new` to change the paths.

## Install another version

`reef-pi install -version V` downloads the release package for version `V` (the Git tag, for example `7.0-rc1`) from GitHub and installs it. **Configuration → Admin → Software update** runs the same command. Read [upgrade and rollback](/additional-documentation/upgrade/#in-app-software-update) before using either, because it does no checksum check and takes no backup.
