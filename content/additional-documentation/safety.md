---
author: "Marc Kruithof"
date: 2018-03-16
linktitle: Safety
title: Safety and bench validation
highlight: true
weight: 4
keywords:
- safety
- reef-pi
- reef tank
- controller
- raspberry pi
- coral
---

Water, electricity, heating and uncontrolled dosing can cause injury and damage to property and livestock. This software is not a certified safety controller. Never work on live mains wiring or improvise electrical protection. Use properly rated, enclosed equipment and qualified electrical help for mains installations. Keep power and equipment dry and follow applicable safety requirements and manufacturer instructions.

**7.0 RC1 is a bench-testing release.** The [published validation notes](https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1) report software tests and extracted-package smoke tests, not independent physical ATO/pump or unattended-operation qualification. Later development commits are not included in RC1.

## Safe preparation

- Keep the aquarium on its proven controller or independent care. Do not attach a pump, heater, dosing motor, mains appliance or live aquarium equipment to the test controller.
- Use spare hardware, a compatible real sensor and a protected low-voltage dummy load of known ratings. Use a suitable independent indicator, meter or logger that measures the actual test output, not reef-pi's software state. If you cannot independently verify the output safely, record the test as simulated only.
- Arrange a readily accessible independent way to remove test power; supervise the entire run. Verify wiring/pin selection while power is disconnected. Never short pins or intentionally damage wiring to create a fault.
- Before testing, remove unrelated schedules and competing control paths, confirm the actual output is OFF, and preserve recovery media. Any unexpected ON, repeated restart, shutdown failure or ambiguous sensor state is a stop condition. Remove test power using the independent cutoff rather than waiting for the software.

## Bench validation matrix

Use the [ATO and automation guide](/guides/automation/) for RC1 options. Pick an inert output and a small nonzero one-shot timeout for the dry bench, accounting for sampling and debounce. Record observed transitions against an independent time source. These are proposed acceptance checks, not results of a physical RC1 test.

| Case | Expected evidence |
| --- | --- |
| Sensor-only test | Both low and full readings match independent sensor positions; no output is driven. |
| Normal refill | Dummy output starts only on confirmed low and actually turns OFF on full. Observe the final OFF state after the run. |
| Already full / transient low | No unexpected ON; bouncing below the configured debounce does not call for refill. |
| Stuck low during one-shot | Positive timeout requests OFF without extending on repeated trigger. Independent measurement must show OFF within the chosen acceptance bound. |
| Sensor fault | Use a documented safe sensor fault simulation or supported fixture, not a short or hot rewiring. Verify actual OFF and reported fault; distinguish a disconnected input that merely appears low from an input read error. |
| Disable or clean service stop | While the inert load is ON, request disable or stop; independently verify OFF and record any reported errors. |
| Interrupted service / power cycle | On the isolated bench only, verify output state during interruption, during boot and after service startup. A stopped process cannot guarantee a stuck output turns OFF. Do not assume restart is a safe reset. |
| Timer/macro overlap | Confirm no unintended rearm or output conflict when a trigger arrives during a one-shot; failed macro steps must not be assumed to undo earlier commands. |

For every fault, separately record controller state, sensor reading, output measurement, shutdown latency, error/alert, and behavior after restart. If a test fails, independently isolate power, document it and do not mark subsequent cleanup as a passed shutdown. Resolve the cause before another supervised test. A fresh explicit command after checks is safer than automatically rearming a faulted controller.

## Before any deployment

Use the stable known-good release and follow hardware manufacturers' requirements. Even a successful dummy-load test does not certify a pump, relay or full aquarium installation. Independent physical limits appropriate to the aquarium, sensor redundancy where required, and tested local fallback are necessary; software alerts are not protection against every fault. The release candidate does not establish safety for unattended top-off or PCA9685-dependent setups.

See [upgrade and rollback](/additional-documentation/upgrade/) and [backup and restore](/additional-documentation/backup/) for recovery planning. If reporting a bug, provide precise build, board/OS, configuration and redacted evidence without exposing credentials.
