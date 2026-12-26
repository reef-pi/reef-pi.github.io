---
author: "Michael Lane"
date: 2020-05-14
linktitle: API
title: API
highlight: true
weight: 20
aliases:
- /additional-documentation/api/
keywords:
- api
- swagger
- open api
- OAS
- reef-pi
- reef tank
- controller
- raspberry pi
---

## Version-matched API reference

reef-pi provides an HTTP JSON API used by its web interface. For 7.0 RC1, see the [pinned OpenAPI 3.0.3 specification](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/openapi/openapi.yaml). A running installation includes its own API documentation at `/assets/api.html` (append this path to the controller's address). Use the documentation for the version you actually run.

Session authentication uses the `auth` cookie set by `POST /auth/signin`; send JSON with the appropriate Content-Type and use the same controller origin. Keep credentials and session cookies private. Verify write requests on a spare controller first.

The [archived version 3.x API](/api.html) remains available for historical reference; it is not the 7.0 specification.
