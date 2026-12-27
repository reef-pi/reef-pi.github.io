---
author: "reef-pi contributors"
title: Automation, timers and one-shot top-off
linktitle: Automation and ATO
highlight: true
weight: 4
---

This guide describes the published [7.0 RC1](https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1), not later development builds. It is for a spare controller, with a safe low-voltage dummy load and independent observation. Read the [safety checklist](/additional-documentation/safety/) first. Do not use this candidate for unattended aquarium top-off.

## Start with a sensor and equipment

In Configuration → Connectors, add a suitable inlet for a compatible level sensor. Confirm the driver's pin numbering and physical wiring against the manufacturer's documentation. Then create a named test equipment item on a verified safe outlet. Keep real pumps, heaters, lights and mains loads disconnected. Use only a commercially made, protected low-voltage test fixture with known ratings; consult a qualified person if unsure.

Start with ATO control disabled (sensor-only). Check dry/low and full/high states independently before allowing the controller to act. In the RC1 controller's logical input convention, 0 requests refill and 1 requests OFF; do not assume the physical sensor polarity. Record the readings and correct the inlet configuration before enabling control.

## Continuous versus one-shot ATO

In ATO, create a named controller, select its **Inlet**, set **Check Frequency** in seconds, and initially leave **Status** disabled. For the dummy output test, select **Control** = Equipment and **Target** = the test equipment. The **Debounce** field delays response to a low reading across samples; it is not a maximum run duration.

- Continuous ATO checks the inlet at the configured interval while enabled. A full reading commands OFF. Do not assume every continuous-mode fault guarantees shutdown.
- **One Shot** runs one operation when commanded and returns the ATO to disabled after a successful full reading (a sensor-only one-shot instead completes on a low reading). Start with the one-shot disabled in stored configuration, and trigger it explicitly. The running status is transient. Starting a disabled one-shot is not intended to persist an enabled state across restart.
- **One-shot pump timeout (seconds)** is an optional elapsed-time limit for controlling one-shots. It includes the first sampling delay and debounce from worker start; retriggering an active one-shot does not extend it. Zero disables the timeout. Choose a nonzero limit sized for the harmless bench fixture, accounting for the check period and debounce. A software timeout is not an independent electrical cutoff: a blocked driver, stuck relay, process stall or loss of power can still violate the expected output state.
- **Alerts** and **Disable on alert** are additional operating safeguards, not substitutes for direct verification. Configure and test alert delivery separately.

The controller attempts and retries OFF on one-shot timeout, read/control failure and worker panic; a failed shutdown is reported and can block a new ON command. These software paths are covered by tests, not certified physical safety. See the [RC1 ATO source](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/modules/ato/ato.go), [shutdown handling](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/modules/ato/shutdown.go) and [release notes](https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1).

**Important macro target limitation:** In RC1, a macro target does not act like equipment. An OFF command to a macro is a no-op, not a reverse run or cancellation. Do not use an ATO macro target as a pump shutoff or independent high-level interlock. For a simple bench refill use equipment directly, leaving all other automation disabled.

## Macros

A macro sequences commands across equipment, ATO, temperature, lighting, dosing, pH, timers and other macros. Steps also include wait (seconds), alert and PWM. Test each step independently before combining them.

For a safe bench example, have an inert test equipment item turn ON, wait briefly, then turn OFF. Observe physical output ON and OFF using an independent rated indicator or logger. Run it manually before scheduling. The sequence stops when a step returns an error; earlier effects remain. A reversible macro executes steps in reverse order and inverts the boolean actions; a reverse run is not a rollback to prior state and does not automatically undo arbitrary PWM values, waits or alerts.

When a macro starts a one-shot ATO, the one-shot starts in the background; the macro can advance before ATO completion. Do not use the next macro step as proof that refill has completed. Avoid circular/nested triggers, overlapping schedules and competing controllers for one output. A wait step sleeps for its duration; the RC1 macro stop implementation waits for active runs, not a general cancellation facility. A stopped process can leave real hardware in its existing state.

See [macro execution](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/modules/macro/macro.go), [step definitions](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/modules/macro/step.go) and [macro lifecycle](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/modules/macro/subsystem.go).

## Timers

A timer schedules commands by second, minute, hour, day, month and weekday using the controller's system time. Check the Pi's time zone and clock before testing. Timer targets include equipment, ATO, camera, doser, lighting, pH, temperature, macros and reminders. Save a disabled timer first, verify the selected target and schedule, then enable it for the bench.

A duration/revert operation requests the opposite boolean command after the interval. This is not a guaranteed physical OFF or a restoration of arbitrary prior state; macros do not implement OFF cancellation. Some subsystems use a specialized timed command; other paths wait and request the opposite state. Avoid testing overlapping commands until the single timer works. Disable automatic triggers before changing the fixture and independently check output OFF. See [timer schedule validation](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/modules/timer/job.go) and [timer execution](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/modules/timer/runner.go).

## Record a bench run

Follow the [physical safety validation matrix](/additional-documentation/safety/#bench-validation-matrix), record release, board, OS, settings and measurement timestamps, and note failures and untested cases. No UI reading, simulated device or completed command alone proves physical shutdown.
