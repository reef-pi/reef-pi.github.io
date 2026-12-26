---
title: Component selection checklist
linktitle: Parts and materials
highlight: true
weight: 4
aliases:
- /general-guides/bom/
---

There is no universal bill of materials for every reef-pi build. The previous provisional parts list did not cover all board generations or current hardware. Use the manufacturer-rated components and exact hardware documentation for the features you plan to test.

- Start with a compatible Raspberry Pi, supported OS image, correctly rated power supply and spare storage. See the [installation and package selection guide](/guides/install/) for the published candidate's actual test coverage.
- Select compatible sensors, driver interfaces and connectors for your particular modules. Check pin, channel and voltage requirements against the hardware documentation and [RC1 driver matrix](/additional-documentation/drivers/), not a historic wiring diagram.
- Use protected low-voltage test fixtures, independently measured inert outputs and proper enclosures appropriate to your equipment. Follow [bench safety](/additional-documentation/safety/). Do not improvise mains wiring.
- The [historical module-specific build guides](/guides/intro/) link to example parts lists from Adafruit. Verify current specifications, availability and electrical ratings before choosing them; those lists are not a current certification or required shopping list.
