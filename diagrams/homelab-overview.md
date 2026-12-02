# Homelab Overview

This diagram is the quickest way to understand how internet access, private networks, compute, storage, DNS, and selected public services fit together.

> [!TIP]
> Start at the internet edge, follow the private path through the gateway, then compare it with the separate Cloudflare path used only for intentionally published services.

## Diagram

![Sanitized KeepItTechie homelab architecture](homelab-overview.svg)

| Format | Best For |
|---|---|
| [SVG](homelab-overview.svg) | Crisp reading in the browser |
| [PNG](homelab-overview.png) | Slides, posts, and video production |
| [Mermaid source](homelab-overview.mmd) | Text-based editing and version control |
| [Excalidraw](homelab-overview.excalidraw) | Visual editing and annotation |

## How to Read This

Blue nodes carry network traffic, purple nodes run workloads, green nodes store data, and orange nodes mark the public edge. The gray client group reaches private services through the gateway; only selected applications follow the tunnel and reverse-proxy path.

## Key Takeaways

- Network policy, DNS, compute, and storage are separate responsibilities.
- Most services remain private even when a few applications are published.
- Backups and observability support the whole environment rather than one app.

## Public-Safe Notes

- Names, addresses, VLAN IDs, and provider-specific identifiers are intentionally omitted or generalized.
- The diagram teaches the architecture pattern; it is not an operational inventory.
