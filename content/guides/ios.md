---
author: "reef-pi contributors"
title: "reef-pi iOS app"
linktitle: iOS app
highlight: true
weight: 11
---

reef-pi iOS is a native iPhone app for watching and controlling a reef-pi controller. It talks straight to the controller over your home network, using the same HTTP API as the web interface. There is no cloud service and no account to create.

The app is open source, in [reef-pi/reef-pi-iOS](https://github.com/reef-pi/reef-pi-iOS). It is not in the App Store yet, so for now you build it from source with Xcode (see [Build and install](#build-and-install)).

## What it does

- A dashboard with live readings for temperature, pH and ATO, plus current alerts.
- A screen for each feature: Temperature, pH, ATO, Lighting, Dosing, Equipment, Timers, Macros, Journal and Camera, and the controller's configuration.
- Finds controllers on your network by Bonjour, or adds one from a QR code or by typing its address. You can keep several controllers.
- Face ID or Touch ID before switching equipment, if you turn it on.
- Home Screen widgets and Live Activities for ATO and dosing runs.
- Local notifications when the controller raises a new alert.

The app follows the web interface's names for pages and settings, so the [UI quick-start](/guides/quickstart/) applies to both.

## Connect to your controller

1. Install reef-pi on the controller and sign in to the web interface once, as the [installation guide](/guides/install/) describes. Change the default user name and password first.
2. Open the app and allow **Local Network** when iOS asks. Without it the app cannot reach any controller.
3. Pick the controller from the list the app finds, or add its address, then sign in with the same user name and password as the web interface.

Which addresses work depends on iOS's rules for plain HTTP:

| Address | Works? |
|---|---|
| `http://` with a private IP address (`192.168.x.x`, `10.x.x.x`, `172.16.x.x`) or a `.local` name | Yes |
| `http://` with a `.lan` or `.home` name, a public address or a `100.64.x.x` VPN address | No, iOS blocks it. Use the private IP address. |
| `https://` with the certificate reef-pi makes for itself, at a private IP address or a `.local` name | Yes, after you confirm its fingerprint |
| `https://` with that certificate at any other address | No |

Without `http://` or `https://` in front, the app uses `http://`. A controller on port 80 needs no port number.

### HTTPS

When HTTPS is turned on in **Configuration → Settings**, reef-pi makes its own certificate, which no authority vouches for. The first time you connect, the app shows the certificate's SHA-256 fingerprint and sends nothing, not even your user name, until you tap **Trust**. Compare it with the one on the controller:

```sh
openssl x509 -in /var/lib/reef-pi/server.crt -noout -fingerprint -sha256
```

From then on the app accepts only that certificate from that address. If the controller presents a different one, the app stops and shows both fingerprints. reef-pi only makes a new certificate if its files are gone, so find out why before you trust a changed one.

Turning HTTPS on changes the controller's address. Restart reef-pi, then add the controller to the app again with `https://` in front.

### Away from home

The app only works on the same network as the controller. Do not open reef-pi to the internet to reach it from outside; see [remote access](/additional-documentation/remote/).

## Privacy

The app collects nothing. It has no analytics, crash reporting or advertising code. The controller's address and your password stay in the iOS Keychain, and readings for the widgets are kept on the phone. The app connects only to your controller. The full [privacy policy](https://github.com/reef-pi/reef-pi-iOS/blob/main/PRIVACY.md) lists each permission and why it is used.

## Build and install

You need a Mac with Xcode 26.4 or newer, and an iPhone on iOS 26.4 or newer.

```sh
git clone https://github.com/reef-pi/reef-pi-iOS
cd reef-pi-iOS
make build     # Debug build for the simulator
make test      # unit tests
```

The simulator shows simulated data, so you don't need a controller to try it. The [development guide](https://github.com/reef-pi/reef-pi-iOS/blob/main/docs/development.md) covers running it against reef-pi on your Mac or a Raspberry Pi, installing it on your own iPhone with your Apple developer account, and fixing common problems.

## Report a problem

Open an issue in [reef-pi/reef-pi-iOS](https://github.com/reef-pi/reef-pi-iOS/issues). Problems with the controller itself go to [reef-pi/reef-pi](https://github.com/reef-pi/reef-pi/issues).
