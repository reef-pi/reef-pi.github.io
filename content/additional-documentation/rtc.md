---
author: "Hector Espert"
date: 2021-08-07
linktitle: rtc
title: Real-time clock
highlight: true
weight: 8
keywords:
- reef-pi
- reef tank
- controller
- raspberry pi
- coral
- rtc
- clock
---

A [real-time clock](https://en.wikipedia.org/wiki/Real-time_clock) keeps the time while the Pi is off or offline, so timers and lighting schedules start at the right time after a power cut without waiting for the network.

- **Raspberry Pi 5 and 500** have a real-time clock built in. Fit the official rechargeable battery to the J5 (BAT) connector and it keeps time while unpowered; see the [Raspberry Pi documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#real-time-clock-rtc).
- **Older models** (Pi 4, Pi 3, Pi Zero) have no clock and need an external I²C module, such as a DS3231 board.

Guides for adding an external module:
- https://learn.adafruit.com/adding-a-real-time-clock-to-raspberry-pi
- https://pimylifeup.com/raspberry-pi-rtc/
