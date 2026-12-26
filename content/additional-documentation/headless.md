---
author: "Andy McKay"
date: 2017-10-30
linktitle: headless
title: Headless setup
highlight: true
weight: 6
---

A headless controller uses SSH and a browser instead of a keyboard or display. Use [Raspberry Pi Imager](https://www.raspberrypi.com/software/) and the [official getting started instructions](https://www.raspberrypi.com/documentation/computers/getting-started.html). The historical Stretch-era instructions for editing `dhcpcd.conf` and using the default pi account are not current Raspberry Pi OS setup instructions.

- In Imager, select the correct board and OS, configure a unique hostname and account, enable SSH with your public key, and configure Wi-Fi credentials and country if needed. Use a spare card; imaging erases it.
- After boot, find the address using your router's DHCP lease list or hostname-based discovery on your local network. Verify the SSH host key from the device or another trusted channel before accepting it. Use a DHCP reservation if a stable address is needed.
- If first-boot networking or SSH fails, use a local console to diagnose it rather than weakening SSH host-key checks. Keep a working recovery path before making remote network changes. Follow current [Raspberry Pi networking documentation](https://www.raspberrypi.com/documentation/computers/configuration.html), not legacy static-IP file instructions.
- Follow the [installation guide](/guides/install/) to select and verify the software package and start the service. For a disconnected network, download the correct package, its checksum manifest and any needed OS dependencies on a trusted connected computer, then transfer them locally. This describes the required preparation, not a verified offline installation procedure.

Use reef-pi from your trusted local network; avoid direct exposure to the internet.
