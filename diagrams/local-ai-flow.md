# Local AI Flow

This diagram shows a private AI request path from local clients to an inference runtime, GPU, and model storage.

> [!TIP]
> Start with either the user interface or an application, then follow the shared private API path to inference.

## Diagram

![Sanitized local AI request flow](local-ai-flow.svg)

| Format | Best For |
|---|---|
| [SVG](local-ai-flow.svg) | Crisp reading in the browser |
| [PNG](local-ai-flow.png) | Slides, posts, and video production |
| [Mermaid source](local-ai-flow.mmd) | Text-based editing and version control |
| [Excalidraw](local-ai-flow.excalidraw) | Visual editing and annotation |

## How to Read This

The optional interface and local applications share a private API endpoint. The inference runtime loads models from local storage and uses the GPU when the workload supports it.

## Key Takeaways

- A stable API separates applications from the underlying model runtime.
- Model storage and GPU resources can remain centralized.
- Local processing reduces third-party data exposure but still requires access controls and logging discipline.

## Public-Safe Notes

- Model names, hardware identifiers, ports, and host addresses are generalized.
- No public endpoint is implied by this architecture.
