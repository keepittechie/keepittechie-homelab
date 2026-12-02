# Changelog

All notable changes to this public homelab documentation repo will be documented in this file.

This project uses documentation-focused versioning. Releases mark meaningful documentation milestones, not deployable app versions.

## [Unreleased]

### Added

- Rendered SVG and PNG diagrams plus editable Mermaid and Excalidraw sources for all six architecture flows.
- Documentation style guide covering page structure, visual language, accessibility, and public-safety review.
- Public-safe network privacy and segmentation guide covering encrypted DNS, role-based isolation, directional discovery, and ISP visibility limits.
- Omada Fusion gateway service documentation.

### Changed

- Redesigned the main navigation and diagram pages around clearer reader goals and a shared visual system.
- Updated current network architecture, inventories, catalogs, and diagrams from the legacy pfSense design to Omada Fusion.
- Documented redundant Pi-hole and local Unbound resolvers with authenticated Quad9 DNS over TLS.

### Fixed

## [0.1.0] - 2026-06-17

### Added

- Public-safe README and beginner navigation for KeepItTechie readers.
- Documentation index, viewer guide, glossary, and service-page reading guide.
- Service matrix for comparing service purpose, access level, host role, and backup priority.
- Core infrastructure docs for pfSense, Pi-hole, Proxmox, Proxmox Backup Server, reverse proxy, and Cloudflare Tunnel.
- Storage, backup, and monitoring docs covering Synology NAS, Linux ZFS storage, restore test evidence, Grafana, Prometheus, Loki, and exporters.
- App, media, local AI, dashboard, documentation, personal app, and automation service docs.
- Public-safe Mermaid diagrams for the homelab overview, DNS flow, backup flow, reverse proxy flow, local AI flow, and monitoring flow.
- Sanitized configuration examples for NGINX, Docker Compose, Prometheus, Pi-hole local DNS, Cloudflare Tunnel, and environment files.
- Contribution guidance, pull request template, issue templates, screenshot policy, and GitHub repo settings guidance.
- Lightweight docs quality workflows and local scripts for Markdown links, diagram structure, public-safety checks, and whitespace checks.
