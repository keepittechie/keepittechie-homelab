# Monitoring Flow

This diagram follows metrics and logs from infrastructure sources through collection, storage, dashboards, alerts, and operational review.

> [!TIP]
> Read left to right, then follow the feedback arrow from verification back into the monitored environment.

## Diagram

![Sanitized monitoring and operational feedback flow](monitoring-flow.svg)

| Format | Best For |
|---|---|
| [SVG](monitoring-flow.svg) | Crisp reading in the browser |
| [PNG](monitoring-flow.png) | Slides, posts, and video production |
| [Mermaid source](monitoring-flow.mmd) | Text-based editing and version control |
| [Excalidraw](monitoring-flow.excalidraw) | Visual editing and annotation |

## How to Read This

Hosts, services, and network devices feed metrics and logs into separate collectors and stores. Dashboards support investigation, alerts prompt review, and verification confirms whether a corrective action worked.

## Key Takeaways

- Metrics and logs answer different questions and work best together.
- Alerts should lead to a review and verification loop, not blind automation.
- Monitoring infrastructure should remain private unless a specific access path is justified.

## Public-Safe Notes

- Alert destinations, retention settings, credentials, and internal addresses are omitted.
- Product names illustrate roles and can be replaced by equivalent tools.
