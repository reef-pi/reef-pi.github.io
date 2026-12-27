---
author: "reef-pi contributors"
date: 2026-12-27
linktitle: remote
title: Remote Access
highlight: true
weight: 5
---

reef-pi is meant to be reached only on your home network. Its web interface and API are not hardened for the open internet, and some endpoints (such as `/x/metrics` when Prometheus is on) need no sign-in. **Do not forward a router port to reef-pi or put it on a public address.**

To reach the controller from away, join the controller and your phone or laptop to a private network that only your devices can use, and open reef-pi over that.

## Option 1: a private VPN (recommended)

A mesh VPN such as [Tailscale](https://tailscale.com/kb/1017/install) or your own [WireGuard](https://www.wireguard.com/quickstart/) server gives each device a private address that only your other devices can reach.

1. Install the VPN on the Raspberry Pi and sign it in, following the VPN's own Raspberry Pi or Debian instructions.
2. Install it on your phone or laptop and sign in to the same network.
3. Open reef-pi at the Pi's VPN address, for example `http://100.x.y.z/`. Packaged reef-pi listens on port 80, so no port number is needed; a development build uses port 8080.
4. Keep reef-pi's own user name and password changed from the default, and use the VPN's access controls to limit which devices can reach the Pi.

Tailscale addresses are in the `100.64.0.0/10` range. The [reef-pi iOS app](/guides/ios/) cannot use plain `http://` to such an address, because iOS blocks it. Use the web interface in Safari over the VPN instead.

## Option 2: remote desktop on the Pi

[Raspberry Pi Connect](https://www.raspberrypi.com/documentation/services/connect.html) lets you reach the Pi's desktop or shell from a browser, signed in with your Raspberry Pi ID. From the Pi's own browser you can then open reef-pi at `http://localhost/`. This needs Raspberry Pi OS with a desktop for screen sharing, and it is slower than a VPN.

## Before you rely on it

- Test remote access while you are at home, and keep a way to reach the Pi locally if the VPN stops.
- A VPN does not replace alerts. Set up [notifications and telemetry](/additional-documentation/telemetry/) so you hear about problems without having to look.
- Read [safety and bench validation](/additional-documentation/safety/) before changing equipment from a distance.

Older versions of this page described Tor hidden services and RealVNC Connect. Those steps used onion-service options that current Tor no longer supports and are no longer recommended.
