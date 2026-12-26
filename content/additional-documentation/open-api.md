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

reef-pi provides an HTTP JSON API used by its web interface. For 7.0 RC1, see the [pinned OpenAPI 3.0.3 specification](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/openapi/openapi.yaml). A running installation includes its own API documentation at `/assets/api.html` (append this path to the controller's address). Its raw version-matched spec is at `/assets/openapi.yaml`. The RC1 rendered Redoc page loads a script from an external CDN; use the raw spec when avoiding external requests. Use the documentation for the version you actually run.

Session authentication uses the `auth` cookie set by `POST /auth/signin`; send JSON with the appropriate Content-Type when submitting credentials, and use the same controller origin. The generated OpenAPI document does not cover every legacy or diagnostic route; check the [RC1 router](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/daemon/api.go) when a route is not in the spec.

For a read-only example, sign into your isolated bench controller normally in a trusted browser, then use its developer console on that same controller page (not a third-party page):

```js
const response = await fetch('/api/equipment', { credentials: 'same-origin' })
if (!response.ok) throw new Error(`Equipment HTTP ${response.status}`)
const items = await response.json()
console.log(items.map(({ name, on }) => ({ name, on })))
```

This reads equipment state without issuing commands or placing credentials/cookies into the shell history. A 401 indicates authentication is required. Keep session cookies, equipment names and settings private. Do not post full telemetry credentials; RC1's telemetry API may return sensitive configuration fields. Restrict UI/API access to a protected LAN, and never expose diagnostic routes directly to the internet. Verify write requests only on spare isolated controllers. The [observability guide](/additional-documentation/telemetry/) describes the separate unauthenticated metrics route and optional authenticated profiling.

The [archived version 3.x API](/api.html) remains available for historical reference; it is not the 7.0 specification.
