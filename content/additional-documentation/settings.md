---
author: "reef-pi contributors"
date: 2026-12-27
linktitle: settings
title: Settings and navigation
highlight: true
weight: 3
---

This page is a reference for the parts of the 7.0 RC1 web interface outside the feature pages: how navigation is laid out, every section of **Configuration**, and the Journal. The [UI quick-start](/guides/quickstart/) walks through first setup. The [reef-pi iOS app](/guides/ios/) uses the same names.

## Navigation

On a computer, the sidebar groups pages in three sets:

- **Observe:** Dashboard, Journal, Camera.
- **Operate:** Equipment, Timers, Macros, Lights, Temperatures, ATO, pH, Dosers.
- **Configure:** Configuration.

On a phone, the bottom bar shows the first four pages you have turned on, and **More** holds the rest. A page only appears once its capability is on in **Configuration → Settings → Capabilities**. Each page opens with a one-line description of what it is for.

The bell in the page header is the alert center. It lists alerts the controller has raised, such as a health check or a sensor going out of range.

## Configuration

**Configuration** has eight tabs: Settings, Connectors, Telemetry, Authentication, Drivers, Errors, Admin and About.

### Settings

Settings has four sections. Select **Update** at the bottom to save, then reload the controller from **Admin** if you changed capabilities.

**Controller**

| Setting | What it does | Default |
|---|---|---|
| Name | The controller's name, shown in the interface | `reef-pi` |
| Interface | The network interface whose address reef-pi reports | `wlan0` |
| Address | Where the web server listens, as `host:port`, with an **http://** or **https://** switch | `0.0.0.0:80`, http |
| Rpi Pwm Frequency | PWM frequency for the Pi's own PWM pins, in Hz | 100 |
| Language | The interface language: English, French, Spanish, Portuguese, German, Italian, Dutch, Hindi, Persian or Chinese | English |

Changes to the address or protocol take effect when reef-pi restarts. Keep a way to reach the Pi (a keyboard and screen, or SSH) in case the new address doesn't work.

**Appearance** sets the colour theme for this browser: **System** (follow the device's light or dark setting), **Light**, **Dark**, **Actinic** (reef blue, for night) or **Classic** (the original reef-pi green).

**Capabilities** turns features on and off. A new install has Dashboard, Health check, Equipment, Timers, Temperatures, ATO, Macros and Configuration on. Lights, Camera, Dosers, pH and Journal start off. Turning a capability off hides its page; it doesn't delete what you set up there.

**Advanced**

| Setting | What it does |
|---|---|
| Display | Controls an official Raspberry Pi touchscreen's backlight and brightness |
| Notification | Saved but not used by the controller in this release |
| Enable profiling | Turns on Go profiling at `/debug/pprof/`; see [telemetry](/additional-documentation/telemetry/) |
| Enable Prometheus | Serves metrics at `/x/metrics`, without sign-in; see [telemetry](/additional-documentation/telemetry/) |
| Enable cors | Lets web pages on other addresses call the API. Leave it off unless you know you need it |
| Dev Mode | Uses simulated drivers instead of real hardware, for testing. Turn it off on a working controller |

The health check settings under Advanced raise an alert when memory use, CPU load or CPU temperature goes over the limits you set (**Max memory**, **Max CPU**, **Max CPU Temp (°C)**). **Enable periodic status reports** sends a summary on the cron schedule in **Report schedule (cron)**, for example `0 8 * * *` for 8 AM every day. Alerts and reports are sent through the email or Adafruit IO settings in [telemetry](/additional-documentation/telemetry/).

### HTTPS

Switching **Address** to **https://** makes reef-pi serve its pages over TLS. reef-pi makes its own certificate the first time (`server.crt` and `server.key` in its working folder, `/var/lib/reef-pi` for the packaged service). No authority vouches for it, so browsers warn about it. Check the fingerprint on the Pi before you accept it:

```sh
openssl x509 -in /var/lib/reef-pi/server.crt -noout -fingerprint -sha256
```

The iOS app shows the same fingerprint and asks you to trust it; see [the iOS app page](/guides/ios/#https). HTTPS protects the connection on your network. It does not make reef-pi safe to put on the internet.

### Connectors and Drivers

Drivers describe the hardware boards reef-pi talks to. Connectors (inlets, outlets, jacks, analog inputs) name the pins or channels on those boards that features use. See the [driver and connector reference](/additional-documentation/drivers/).

### Telemetry

Email notifications, Adafruit IO, MQTT and how long readings are kept. See [telemetry and metrics](/additional-documentation/telemetry/).

### Authentication

Changes the user name and password for signing in. A new install uses `reef-pi` / `reef-pi`. If you are locked out, see [forgotten password](/additional-documentation/cli/#forgotten-password).

### Errors

Errors lists problems the controller recorded, with the time, the module and the message, newest first. **Dismiss** removes one; **Clear all** removes them all. Errors stay listed until you clear them, so an old error doesn't always mean something is wrong now.

### Admin

Admin has **Reload** (restart the reef-pi service), **Reboot** and **Power off** (the whole Pi; powering off may need someone at the Pi to start it again), signing out on this device, exports and imports the database (see [backup and restore](/additional-documentation/backup/)), and has **Software update** (see [in-app software update](/additional-documentation/upgrade/#in-app-software-update) before using it).

### About

Shows the installed version and build details. Include them when you report a problem.

## Journal

The Journal keeps notes and manual measurements, such as test-kit results or livestock added. Turn on **Journal** in Capabilities to see it under Observe.

1. Add a journal and give it a name, a description and a unit (for example `Alkalinity` in `dKH`).
2. Open it and select **Add entry** to record a value, a comment and the date.
3. **Recent entries** shows the latest values. To chart a journal, add a journal cell to the dashboard grid (see the [UI quick-start](/guides/quickstart/#dashboard-and-chart-layout)).
