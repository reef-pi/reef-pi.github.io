---
author: "Ranjib Dey"
date: 2017-07-21
linktitle: Telemetry
title: Telemetry, metrics and alerts
highlight: true
weight: 5
aliases:
- /build-guides/telemetry/
keywords:
- reef-pi
- controller
- raspberry pi
- prometheus
- mqtt
---

This page describes the published [7.0 RC1](https://github.com/reef-pi/reef-pi/releases/tag/7.0-rc1). Some later builds may change the configuration interface. Telemetry helps observe behavior and diagnose problems: a chart or alert is not a physical safety interlock. See the [bench safety guide](/additional-documentation/safety/).

## Enable Prometheus and verify the scrape route

The RC1 **Configuration → Settings → Advanced → Enable Prometheus** checkbox controls the stored `prometheus` setting, which is off by default. Select Update, then reload from Configuration → Admin on your isolated test controller. The HTTP handler and metric emitter register based on settings at startup.

In RC1, `/x/metrics` is **not authenticated** by the session middleware when enabled. It exposes sensor/usage names and data, host and Go process metrics to clients that can reach the controller. Restrict the controller and scraper to a trusted private network with enforced access controls; do not forward that route (or the UI/API) directly to the public internet.

From an authorized machine on the trusted network, substitute the actual local controller URL in this read-only check:

```sh
curl --fail --show-error http://controller.local/x/metrics
```

For an authenticated settings diagnosis, sign in to the controller normally and inspect only the needed flags using a same-origin browser console (on the controller page, not a third-party website):

```js
const response = await fetch('/api/settings', { credentials: 'same-origin' })
if (!response.ok) throw new Error(`Settings HTTP ${response.status}`)
const settings = await response.json()
console.log({ prometheus: settings.prometheus, pprof: settings.pprof })
```

If the route returns 404, verify exact version, the actual stored setting, and whether a reload completed. A different status, unexpected HTML or unreachable server needs separate diagnosis. Do not edit the raw database or post all telemetry settings; the API can contain private credentials. See [settings UI](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/front-end/src/configuration/settings.jsx), [settings defaults](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/settings/settings.go) and [HTTP route registration](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/daemon/api.go).

A minimal example Prometheus scrape job for one lab controller on a protected network (replace hostname/port and scheme to match the real installation):

```yaml
scrape_configs:
  - job_name: reef-pi
    metrics_path: /x/metrics
    scrape_interval: 15s
    static_configs:
      - targets: ['controller.local:80']
        labels:
          controller: bench-example
```

Validate the configuration with `promtool check config` against your Prometheus configuration file before loading it, and inspect Prometheus Targets. For secure configured HTTPS use the corresponding scheme and trust configuration, not disabled certificate checks. See [Prometheus configuration reference](https://prometheus.io/docs/prometheus/latest/configuration/configuration/). A separate local Node Exporter job is useful for CPU utilization, memory, filesystem and network metrics; it is not part of reef-pi itself.

## Metric names and interpretation

RC1's [telemetry implementation](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/telemetry/telemetry.go) lowercases module and item names, joins them with an underscore and replaces other characters with underscores. Metrics are created as gauges when first emitted. Example names:

| Metric | Meaning |
| --- | --- |
| `system_load5` | Five-minute system load average (not a CPU utilization percent) |
| `system_mem_used` | Used memory percentage |
| `system_cpu_temp` | CPU temperature °C when the thermal file can be read |
| `system_under_voltage` | Under-voltage indication from Pi throttle flags; a zero value is not proof of adequate voltage if reading flags fails. Check logs and the power supply independently. |
| `equipment_bench_indicator_state` | Reported equipment state |
| `inlet_float_switch_state` | Reported raw logical inlet state |
| `ato_refill_state` / `ato_refill_usage` | ATO reading / reported recent hourly usage |
| `water_reading` / `water_heater` / `water_cooler` | Reading and reported usage for a temperature controller named Water; units follow its configured scale/usage |
| `ph_water`, `doser_bench_usage`, `lightname_channelname` | Example module outputs (names depend on configuration) |

Inspect actual metric names and units on your own test instance. Choose names that remain distinct after sanitization. Some metrics exist only after their subsystem runs successfully. For the optional health capability, RC1 samples load/memory/CPU temperature every minute and reads `/sys/class/thermal/thermal_zone0/temp`; a failed sensor read does not emit a fresh CPU temperature gauge. See [health producer](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/telemetry/health.go) and [metric naming](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/docs/telemetry-metrics.md).

### Scrape availability is not producer freshness

`up{job="reef-pi"} == 1` means Prometheus successfully scraped the endpoint, not that a sensor was read recently or the measured hardware state is safe. RC1 gauges retain the last value and do not attach a producer-event timestamp on each emission. A successful scrape of an old gauge can appear current. A constant physical state also legitimately produces unchanged values. Prometheus `timestamp()` on such samples does not tell you when the original device reading occurred.

Track producer freshness separately using available timestamped history, source logs/status, expected sampling intervals, independent measurements and explicit fault/missing-reading tests. Configure alerts for missing/stale evidence rather than assuming a retained value is safe. For standalone inlets, the [RC1 sampler](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/device_manager/device_manager.go) checks every second but publishes on change (and initially); failed MQTT publishes retry after five seconds. ATO readings have their own check cadence, and raw inlet and ATO series are distinct.

## MQTT, cloud telemetry and notifications

In Configuration → Telemetry, configure only the integrations you intend to use. MQTT publishes to a broker with a configurable prefix, client ID, topic QoS and retained flag; use unique client IDs/prefixes for multiple controllers. Example topic with default prefix: `reef-pi/inlet_float_switch_state`. Retention helps new subscribers see the last state but does not prove fresh data. Test through an authorized local broker and do not expose it publicly. RC1's [MQTT client](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/telemetry/mqtt.go) does not verify broker TLS certificates, so do not rely on its TLS configuration as protection over an untrusted network. Restrict it to controlled private connectivity.

Adafruit IO and email notification settings also live in the telemetry section. Use dedicated least-privilege credentials, valid alert recipients and private data policies. Sending cloud telemetry or email transfers data outside the controller; leave integrations disabled unless you deliberately need them. Verify actual alert receipt on a safe test fixture. Health-check notification thresholds include CPU load, memory and optional CPU temperature/status reporting, while module-specific alerts must be configured separately. See [health implementation](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/telemetry/health.go).

## Go runtime profiling

RC1's **Configuration → Settings → Advanced → Enable profiling** is off by default. When enabled and the service restarted, the system subsystem registers `/debug/pprof/` and selected profile, trace, symbol and command-line handlers within the authenticated API router. These can reveal internal process information and add load. Keep profiling disabled during ordinary operation. Use only on an isolated development or test controller via an authenticated private session. Select one short bounded profile where appropriate, compare resource metrics against baseline, and disable profiling after the diagnostic run. A successful HTML response alone does not prove the profile route was enabled (an otherwise unmatched UI route can return the app shell). Inspect content and route behavior.

The [system API implementation](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/modules/system/api.go) and [daemon routing](https://github.com/reef-pi/reef-pi/blob/7.0-rc1/controller/daemon/api.go) establish these boundaries. Neither built-in profiling nor a successful scrape establishes the absence of leaks, runaway goroutines or safe hardware shutdown; use sustained load tests and independent physical checks for that.

See [troubleshooting](/guides/troubleshooting/) and the [version-matched API](/additional-documentation/open-api/) for read-only diagnosis.
