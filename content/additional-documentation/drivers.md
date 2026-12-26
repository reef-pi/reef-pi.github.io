---
author: "reef-pi contributors"
title: Drivers, connectors and Raspberry Pi interfaces
linktitle: Drivers and connectors
highlight: true
weight: 6
---

This reference describes the published [7.0 RC1](https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1), not all later development branches. Registry presence and declared capabilities are software facts, not proof that a particular board, firmware, peripheral or wiring combination works. For package/OS evidence see [Installation](/guides/install/). Keep all tests on spare isolated equipment; follow [bench safety](/additional-documentation/safety/).

## Driver and connector model

A driver describes hardware or a test interface and exposes capabilities. A connector associates a named function with a driver and a pin or channel: an **Inlet** is a digital input, an **Outlet** a digital output, a **Jack** PWM, and an **Analog Input** a reading from a compatible driver. A module such as Equipment, Lights or pH uses the connector instead of addressing the hardware directly. Check the offered pin/channel list and exact hardware documentation before saving. Do not assign competing controllers to one output or reuse a pin already reserved for I²C, 1-Wire, PWM or another peripheral.

## Native Raspberry Pi path

| Interface | RC1 implementation and boundaries |
| --- | --- |
| Digital I/O | The production Linux HAL uses `go-gpiocdev` v0.9.1 with the character-device API, requests a line on **gpiochip0**, and keeps the output line open; inputs are requested/read/released. It does not use the separate legacy direct-memory GPIO implementation for this path. |
| PWM | The native driver uses the Linux sysfs PWM interface at `/sys/class/pwm/pwmchip0`, exposing channels 0 and 1. The duty cycle is a percentage; period/frequency is a separate setting. Do not assume the channel number is the BCM GPIO number. |
| I²C | The shared physical bus opens `/dev/i2c-1`. The driver selects a device address and serializes operations; register reads use a combined write/read ioctl. On identified real Pi hardware, adapter initialization failure produces an unavailable bus and an error rather than silently replacing the missing hardware with a working mock. |
| 1-Wire | Native temperature discovery checks `/sys/bus/w1/devices/28-*` and `10-*`; readings use `w1_slave`, check CRC status and temperature range. A separate DS18B20 driver exposes a Celsius-valued Analog Input using its device ID. These are reads, not a generic 1-Wire write API. |

Source: [digital HAL](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/rpi/hal/digital_pin.go), [Pi driver factory](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/rpi/hal/factory.go), [legacy memory-mapped code](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/rpi/gpio/detect.go), [I²C](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/rpi/i2c/i2c.go), [PWM](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/rpi/pwm/driver.go), [device manager](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/device_manager/device_manager.go) and [temperature reading](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/modules/temperature/sensor.go).

### Check the running board (read-only)

```sh
uname -m
dpkg --print-architecture
cat /etc/os-release
ls -l /dev/gpiochip*
ls -l /dev/i2c-*
ls /sys/class/pwm/
ls /sys/bus/w1/devices/
```

If available, `gpiodetect`, `gpioinfo` and `i2cdetect -l` list chip/line/adapter inventory without scanning I²C device addresses or switching output values. The kernel assigns GPIO chip and I²C adapter numbers; confirm the correct header-controller label and line mapping on your exact board and OS. RC1 has a hard-coded GPIO chip selection, not automatic chip-label discovery: if the expected header controller is not gpiochip0 (especially on boards with additional I/O controllers such as Pi 5), stop and report the mapping rather than forcing a different pin, editing device-node permissions broadly or remapping system devices. The presence of a kernel device does not prove that reef-pi can operate it. The legacy `/dev/gpiomem` path is not a fix for a character-device problem.

For I²C, distinguish adapter number (e.g. 1), peripheral address (e.g. PCA9685 0x40 = decimal 64 if that is the actual address) and output channel (e.g. 0–15 for the PCA9685) from Raspberry Pi BCM GPIO numbering and physical header positions. Use the documented chip address, not an arbitrary bus scan or register write. If required interfaces are absent, see [Raspberry Pi configuration](https://www.raspberrypi.com/documentation/computers/configuration.html) and the Linux [GPIO character-device](https://docs.kernel.org/userspace-api/gpio/chardev.html), [I²C userspace](https://docs.kernel.org/i2c/dev-interface.html) and [PWM](https://docs.kernel.org/driver-api/pwm.html) references.

## Registered driver matrix

These names and capabilities are from the [RC1 driver registry](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/device_manager/drivers/factories.go) and associated factories. UI labels may be friendlier than the type identifier. Digital input/output is abbreviated DI/DO, analog input AI.

| Driver type | Declared capabilities / interface |
| --- | --- |
| `rpi` | DI, DO, PWM; native path above, or no-op pins/PWM in Dev Mode |
| `pca9685` | PWM, DO; one chip per driver with address and frequency; 16 channels |
| `ds18b20` | AI; one specified 1-Wire device |
| `ads1015`, `ads1115`, `ph-board`, `ph-ezo`, `pico-board`, `sht31d` | AI; use board-specific configuration and documented input units |
| `esp32` | DI, DO, AI, PWM; reef-pi's HTTP protocol and configured channel counts |
| `esphome` | DO, AI; device REST interface and selected entity ID/type |
| `wled` | DO, PWM; HTTP JSON LED control |
| `tasmota-http` | DO, PWM; HTTP control; supports configured multi-output use |
| `dli-wpsp`, `shelly1`, `shelly2.5`, `hs103`, `hs303` | DO; network-controlled equipment |
| `hs110`, `hs300` | DO, AI (current monitoring supported by these drivers); verify outlet mapping and firmware |
| `file-digital`, `file-analog` | Test-oriented file-backed DI/DO/PWM and AI respectively; not physical GPIO |

The mock I²C and no-op pin/PWM implementations are development tools, not independent physical drivers. Generic `mock` and standalone `flowmeter` driver types are not registered in this published candidate. Do not advertise later driver work as RC1 functionality. A network protocol implementation does not establish support for every firmware revision, entity or device family: validate against your exact hardware on a safe bench.

### Specific limits

- [PCA9685 factory](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/drivers/pca9685/factory.go) defaults to address 0x40 and 150 Hz; use your own chip specifications, not the default as a wiring instruction. RC1 predates the MODE1/wake fix [#3441](https://github.com/reef-pi/reef-pi/pull/3441) and shutdown fix [#3442](https://github.com/reef-pi/reef-pi/pull/3442). Do not treat it as physically qualified for PCA9685-dependent systems.
- [DS18B20 driver](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/device_manager/drivers/ds18b20/driver.go) provides an analog input for a device ID as an alternative to temperature module discovery. Validate against independent temperature measurements.
- The [RC1 release evidence](https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1) includes Pi Zero W and Pi 3 A+ Trixie package/UI smoke using separate scratch databases. The ARMv7 package was cross-built, and Bullseye native Pi 3 B, Pi 4/5 physical qualification and actual PWM/I²C/pump behavior were not established by that published rehearsal. AMD64 browser/package tests are not Raspberry Pi hardware tests.

When reporting a failure, include exact board/OS/kernel, build, driver type, current adapter/chip inventory, observed connector mapping, redacted errors and independent measurement of the inert output. See [troubleshooting](/guides/troubleshooting/) and [telemetry](/additional-documentation/telemetry/).
