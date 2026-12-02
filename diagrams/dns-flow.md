# DNS Flow

This diagram shows how clients receive DNS settings, resolve private names, filter unwanted domains, and use encrypted upstream resolution.

> [!TIP]
> Follow one request from a client to the gateway, through either Pi-hole, and then to local records or the encrypted upstream resolver.

## Diagram

![Sanitized redundant DNS resolution flow](dns-flow.svg)

| Format | Best For |
|---|---|
| [SVG](dns-flow.svg) | Crisp reading in the browser |
| [PNG](dns-flow.png) | Slides, posts, and video production |
| [Mermaid source](dns-flow.mmd) | Text-based editing and version control |
| [Excalidraw](dns-flow.excalidraw) | Visual editing and annotation |

## How to Read This

The gateway advertises two independent Pi-hole resolvers. Private names stay inside the lab, blocked names stop at the filter, and allowed public lookups continue through local Unbound to an authenticated DNS-over-TLS provider.

## Key Takeaways

- Redundant DNS should run on separate hosts so one maintenance event does not remove name resolution.
- Local records prevent internal service names from leaking upstream.
- Encrypted DNS protects query contents in transit, but it does not hide every destination or traffic pattern from an ISP.

## Public-Safe Notes

- Resolver addresses, local zones, and enforcement rules are generalized.
- This diagram does not imply that every client must be forcibly redirected.
