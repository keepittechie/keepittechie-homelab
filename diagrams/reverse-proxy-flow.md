# Reverse Proxy Flow

This diagram compares private HTTPS access with the deliberately narrower path used for selected public applications.

> [!TIP]
> Compare the two entry paths. Both reach the proxy, but only explicitly published services are reachable from the public side.

## Diagram

![Sanitized private and public reverse proxy flow](reverse-proxy-flow.svg)

| Format | Best For |
|---|---|
| [SVG](reverse-proxy-flow.svg) | Crisp reading in the browser |
| [PNG](reverse-proxy-flow.png) | Slides, posts, and video production |
| [Mermaid source](reverse-proxy-flow.mmd) | Text-based editing and version control |
| [Excalidraw](reverse-proxy-flow.excalidraw) | Visual editing and annotation |

## How to Read This

Private clients resolve internal names and connect to the reverse proxy over HTTPS. Public visitors can reach only approved hostnames through the tunnel and public policy layer; the proxy then routes each request to the intended application.

## Key Takeaways

- A reverse proxy gives services stable names and a consistent TLS boundary.
- A tunnel does not make every private application public.
- Publishing policy should be explicit per hostname and service.

## Public-Safe Notes

- Domains, certificates, tunnel identifiers, and backend addresses are fictional or omitted.
- Authentication and authorization requirements still depend on the application.
