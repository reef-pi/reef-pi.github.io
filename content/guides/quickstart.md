---
author: "reef-pi contributors"
title: "7.0 RC1: UI and feature quick-start"
linktitle: 7.0 UI quick-start
highlight: true
weight: 3
---

This walkthrough is for the published [7.0 RC1](https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1), which introduces the Aquatic Precision responsive interface. Use a spare controller, synthetic data or inert bench fixtures, not an operating aquarium. See [installation and downloads](/guides/install/), [safety](/additional-documentation/safety/) and [backup and restore](/additional-documentation/backup/) before starting. The candidate has passed workstation/browser and isolated Pi package smoke tests, but physical output shutdown, real upgrades and unattended operation are not certified.

## First sign-in and controller settings

1. Open the controller's local address and sign in. Set unique credentials in **Configuration → Authentication** and keep network access private. Do not publish credentials or session details.
2. Open **Configuration → Settings**. Under **Controller**, set **Name**, verify your settings, and under **Capabilities**, select only the features you intend to test. Select **Update**; after capability changes, use **Configuration → Admin → Reload** on the isolated bench.
3. Desktop users can navigate with the sidebar; on a phone use the bottom navigation and **More** for additional modules. The appearance choices include light, dark, actinic and classic themes. Check forms and saved settings on your own device before proceeding.

**Name in RC1:** the Name setting is available, but a dashboard label can still say **Reef Tank** and the navigation still uses reef-pi branding. Name-only navigation and replacing the dashboard label are later changes, not included in RC1. Likewise, RC1 still has a dashboard title and automatic setup panels. See the [RC1 settings](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/front-end/src/configuration/settings.jsx), [system strip](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/front-end/design-system/ui_kits/reef-pi-app/dashboard/SystemStrip.jsx) and [sidebar](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/front-end/design-system/ui_kits/reef-pi-app/shell/Sidebar.jsx).

## Dashboard and chart layout

The RC1 dashboard has a system strip and alert center, configured temperature/pH/ATO tiles, an equipment strip when equipment exists, and a **Finish setup** panel for enabled but unconfigured features. Use chart ranges to inspect observed readings and look for unavailable/stale states. A missing value is not a safe sensor reading.

RC1 also supports saved custom chart layouts. In the system strip's **System menu** (⋮), select **Configure**:

1. Set grid rows, columns, width and height to a modest layout for your screen.
2. Select the chart type and entity for each cell (for example temperature current/history, pH, ATO, light, dosing, journal, health, equipment bar chart or equipment control panel). Use **Unassigned (Blank)** for an empty cell.
3. Select **Update**, wait for the saved result and choose **Back to dashboard**. Reload the page and confirm the selected charts persist.
4. **Reset dashboard config** clears the browser-local automatic-tile configuration. It does not reset the server-saved chart grid or remove equipment/sensor instances. To edit the saved grid, use Configure and Update. Dedicated automatic tiles and the setup panel are separate from the custom grid in this candidate.

The [RC1 dashboard render path](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/front-end/src/dashboard/main.jsx), [saved charts](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/front-end/src/dashboard/saved_charts.jsx) and [configuration form](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/front-end/src/dashboard/config.jsx), and [automatic tile configuration](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/front-end/design-system/ui_kits/reef-pi-app/dashboard/DashboardV2.jsx) are the source for this description. Earlier development screenshots/guides may not show this restored custom layout.

## Configure one feature at a time

Each hardware feature depends on its actual driver and connector. Start with safe known inputs or an inert dummy load, and verify the board's pin numbering and ratings using hardware documentation. In **Configuration → Drivers** check your device driver, then **Configuration → Connectors → Add connector** and select the correct type, driver and pin/channel. Do not assume a PWM channel number is a physical GPIO number. Check the [RC1 driver and connector reference](/additional-documentation/drivers/) for the actual interfaces and limitations. Leave unrelated automation disabled.

### Equipment

Create an **Outlet** connector for a verified harmless output. In Equipment, add a named item (for example `Bench indicator`) and select that outlet. Test ON and OFF individually from the Equipment page and dashboard. Confirm actual output state independently; do not assume an accepted UI request proves a relay state. Use the [automation guide](/guides/automation/) for timers and macros.

### Temperatures

For a compatible DS18B20 or other supported temperature input, check that the relevant interface and sensor are discovered. Add a controller on the Temperatures page, choose the **Sensor**, set **Check Frequency** and preferred temperature units, and enable monitoring with control disabled. Inspect the current reading and readings chart, comparing against an independent reference; calibrate if appropriate for the supported sensor.

Define alarm thresholds and heater/chiller settings only on the isolated test setup. The RC1 implementation adds a heater fail-safe on sensor failure, but no live heater safety is established by that software feature. Independently verify fault/shutdown cases before connecting any real heater.

### ATO (water level)

Use a verified **Inlet**, confirm the low/high logical states in sensor-only mode, then use the [one-shot and automation walkthrough](/guides/automation/) for a supervised low-voltage dummy output. Choose a positive elapsed timeout for one-shot testing; software timeout does not guarantee physical OFF. Do not use an ATO macro target as a shutoff. RC1 is not qualified for unattended top-off.

### Lights

For a supported PWM driver, create a **Jack** connector using the driver's channel identifiers. In Lights, create a named item and select its jack. On a bench fixture, begin with a Fixed profile and benign values; inspect actual PWM and confirm output OFF when disabling. The channel editor offers Fixed, Interval, Diurnal, Random, Sine, Lunar, Circadian, Cyclic, Lightning and Solar profiles. Solar uses configured latitude/longitude and timing; assess its settings and local clock before scheduling.

The released RC1 does not contain subsequent PCA9685 MODE1/wake and shutdown fixes ([#3441](https://github.com/reef-pi/reef-pi/pull/3441), [#3442](https://github.com/reef-pi/reef-pi/pull/3442)); PCA9685-dependent setups remain outside this candidate's physical validation. Keep actual aquarium lighting disconnected.

### Dosers

Create the correct test connector and open **Dosers**. Choose the appropriate pump type (DC motor or Stepper) and configured jack/pin where applicable. Keep the device disabled while setting duration, speed and schedule. The DC form includes optional volume, continuous mode and soft-start controls.

The calibration dialog is intended to run a pump at a specified speed and duration, then accept the measured volume to calculate a rate. For an isolated bench, do not dispense anything into an aquarium; only perform physical calibration on a supported test pump with harmless liquid in a separate container and independent measurement. The RC1 screenshots use a development fixture and are not a measured dose. Do not enable scheduled dosing until the chosen hardware and shutdown behavior have been validated elsewhere.

### pH

Configure the appropriate supported driver and analog input connector for your probe. Open pH and create a named probe, select the **Analog Input** and check frequency, and leave control off. Calibrate while the probe is disabled: open **Calibrate**, rinse and use appropriate buffer solutions according to the sensor manufacturer's instructions. Wait for a settled **Current Reading** before storing **Midpoint**, then optional **Second Point** and **Low Point**; verify the displayed stored state for each. Enable monitoring and compare the reading against a reference solution. Do not enable chemical dosing based solely on a displayed value. See the [RC1 calibration source](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/front-end/src/ph/calibration_wizard.jsx).

### Camera

Enable the Camera capability, reload on the bench, and open Camera. The RC1 backend invokes `libcamera-jpeg`; consult the official [Raspberry Pi camera software documentation](https://www.raspberrypi.com/documentation/accessories/camera-software.html) for your OS and camera. Newer camera tools may have different names; verify the command expected by this candidate exists and works with your test hardware before enabling captures.

Check the Camera configuration, choose a safe local image directory, keep any external upload disabled, and try **Take Photo!** against a nonprivate test scene. Verify the captured image, timestamp and error state before enabling periodic capture. Do not publish a real aquarium/home camera feed in a bug report. This description is based on the [RC1 camera form](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/front-end/src/camera/config.jsx) and [capture implementation](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/modules/camera/camera.go), not new physical camera validation.

## Earlier development screenshots

The following examples are public project-generated desktop/mobile screenshots stored in the 7.0 RC1 source tree. They were generated using development fixtures before this documentation update, not recaptured on the exact published RC1 binary. Their form layout is illustrative and may differ (particularly the dashboard grid and name). They contain development-fixture example data, not verified live aquarium measurements. The [upstream guide screenshot method](https://github.com/reef-pi/reef-pi/tree/7.0-rc1/docs/guides) explains how fixtures are generated.

| Feature | Desktop example | Mobile example |
| --- | --- | --- |
| First dashboard | [Desktop](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/01-setup-and-demonstration/images/installation-and-ui-overview-02-dashboard-first-start-desktop.png) | [Mobile](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/01-setup-and-demonstration/images/installation-and-ui-overview-02-dashboard-first-start-mobile.png) |
| Settings | [Desktop](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/01-setup-and-demonstration/images/installation-and-ui-overview-03-settings-rename-capabilities-desktop.png) | [Mobile](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/01-setup-and-demonstration/images/installation-and-ui-overview-03-settings-rename-capabilities-mobile.png) |
| Equipment | [Desktop](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/02-power-controller/images/configure-and-test-04-equipment-list-desktop.png) | [Mobile](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/02-power-controller/images/configure-and-test-04-equipment-list-mobile.png) |
| Temperature | [Desktop](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/03-temperature-controller/images/configuration-testing-02-temperature-new-controller-desktop.png) | [Mobile](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/03-temperature-controller/images/configuration-testing-02-temperature-new-controller-mobile.png) |
| ATO | [Desktop](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/04-water-level-controller/images/configuration-testing-03-ato-new-desktop.png) | [Mobile](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/04-water-level-controller/images/configuration-testing-03-ato-new-mobile.png) |
| Lights | [Desktop](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/05-light-controller/images/configuration-testing-05-light-fixed-profile-desktop.png) | [Mobile](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/05-light-controller/images/configuration-testing-05-light-fixed-profile-mobile.png) |
| pH | [Desktop](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/06-ph-monitoring/images/configuration-and-calibration-02-ph-calibration-desktop.png) | [Mobile](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/06-ph-monitoring/images/configuration-and-calibration-02-ph-calibration-mobile.png) |
| Dosing | [Desktop](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/07-dosing-controller/images/configuration-testing-03-doser-new-pump-desktop.png) | [Mobile](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/guides/07-dosing-controller/images/configuration-testing-03-doser-new-pump-mobile.png) |

For physical component background, consult the external Adafruit guides linked from the [guide overview](/guides/intro/). The upstream working copies have pending copy-back updates, so older screenshots and wiring examples there should not be mistaken for current UI instructions or tested hardware support. See [troubleshooting](/guides/troubleshooting/) for reporting a reproducible issue.

