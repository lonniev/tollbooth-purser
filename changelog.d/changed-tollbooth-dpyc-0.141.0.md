- tollbooth-dpyc 0.140.0 → 0.141.0, with the `[telemetry]` extra. `service_status`
  publishes `telemetry_version` 1 and a compact `telemetry` snapshot of
  request-driven OpenTelemetry metrics. Hooks stay no-ops when the extra is
  absent; Purser installs it. An OTLP push runs only when
  `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
