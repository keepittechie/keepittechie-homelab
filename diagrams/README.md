# Diagrams

Use these public-safe visuals to understand one architecture question at a time. Every diagram includes a browser-ready SVG, a portable PNG, version-controlled Mermaid source, and an editable Excalidraw scene.

![Sanitized KeepItTechie homelab architecture](homelab-overview.svg)

## Choose a Diagram

| Diagram | Question It Answers | Page |
|---|---|---|
| Homelab Overview | How do the major layers fit together? | [Open overview](homelab-overview.md) |
| DNS Flow | How do private names, filtering, redundancy, and encrypted upstream DNS work? | [Open DNS flow](dns-flow.md) |
| Backup Flow | How do backup copies become proven restores? | [Open backup flow](backup-flow.md) |
| Reverse Proxy Flow | How are private HTTPS and selected public services kept separate? | [Open proxy flow](reverse-proxy-flow.md) |
| Local AI Flow | How do local clients reach models and GPU inference privately? | [Open AI flow](local-ai-flow.md) |
| Monitoring Flow | How do metrics and logs become useful operational feedback? | [Open monitoring flow](monitoring-flow.md) |

## Artifact Formats

| Format | Use It For |
|---|---|
| SVG | GitHub reading, web pages, and lossless scaling |
| PNG | Slides, social posts, thumbnails, and video production |
| Mermaid (`.mmd`) | Fast text edits, reviewable diffs, and regeneration |
| Excalidraw (`.excalidraw`) | Visual rearrangement, annotation, and teaching callouts |

## Visual Language

| Color | Meaning |
|---|---|
| Orange | Internet edge and public entry points |
| Blue | Network, routing, DNS, and traffic control |
| Purple | Compute and application workloads |
| Green | Storage, backup, and retained data |
| Pink | Monitoring and operational feedback |
| Gray | Clients and supporting context |

Arrows show the primary direction of traffic, data, or operational feedback. Each page explains the exceptions and limits that color alone cannot communicate.

## Public-Safe Diagram Rules

- Use `home.example.com`, not a live private domain.
- Use roles or fictional ranges instead of live addresses, subnets, or VLAN IDs.
- Leave out credentials, usernames, emails, tunnel identifiers, and private certificate paths.
- Prefer one clear question per diagram over a complete operational inventory.
- Review both the source and rendered image before publishing.

See the [Documentation Style Guide](../docs/documentation-style-guide.md) for layout, accessibility, and maintenance rules.
