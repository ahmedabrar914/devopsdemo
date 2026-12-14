# SRE Watchdog

An independent Python portfolio lab for synthetic HTTP monitoring. Measures request latency and availability, emits JSON and returns a nonzero exit code on failure.

```mermaid
flowchart LR
  Scheduler --> Probe
  Probe --> Endpoint
  Probe --> JSON
  JSON --> Collector
```

## Run
Python 3.11+; no third-party dependencies.

```sh
python watchdog.py https://example.com --timeout 3
python -m unittest -v
```

Status 0 represents a transport failure. HTTP 2xx is success. Redirects follow Python's default HTTP client behavior. TLS verification is enabled by default. Only probe trusted, operator-configured HTTP(S) targets.

## Design tradeoffs
This is a one-shot probe suitable for a scheduler, not a persistent monitoring service. JSON can be ingested by a log collector. Prometheus export, SLO windows and alert deduplication are future extensions. No production deployment or performance claims are made.

AI-assisted portfolio implementation; review and extend before presenting it as personal work.
