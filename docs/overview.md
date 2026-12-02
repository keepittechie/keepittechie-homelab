# Homelab Overview

The KeepItTechie homelab is a practical Linux and self-hosting environment. It is used for learning, content creation, local services, automation, media, monitoring, storage, and local AI experiments.

The goal is not to make a perfect enterprise network at home. The goal is to build a lab that is understandable, repairable, teachable, and safe enough to expose only the services that truly need public access.

For a guided reading path, start with the [Viewer Guide](viewer-guide.md). To tour what is running in the lab, read [Current Setup](current-setup.md). To build a similar lab in stages, use [Build Your Own Homelab](build-your-own.md). For hardware roles, see [Hardware](hardware.md). For a sanitized role view, see [Public-Safe Inventory](inventory-public.md). New to the terms used here? Keep the [Glossary](glossary.md) nearby. For the visual version of this page, see the [Mermaid homelab overview](../diagrams/homelab-overview.md). For all public-safe architecture diagrams, use the [diagram index](../diagrams/README.md). For the first service deep dives, start with [Core Infrastructure](core-infrastructure.md). For storage, backups, and visibility, read [Storage and Monitoring](storage-monitoring.md). For application, media, local AI, dashboard, documentation, and automation services, read [Apps and AI](apps-and-ai.md). For a quick service-by-service comparison, see the [service matrix](service-matrix.md).

## Design Goals

| Goal | How The Lab Supports It |
|---|---|
| Learn by running real services | Use real DNS, reverse proxying, backups, monitoring, and automation |
| Keep critical services local-first | Private apps stay behind LAN, VPN, or internal DNS |
| Make services easy to find | Use readable names such as `grafana.home.example.com` |
| Separate roles | Firewall, DNS, storage, virtualization, monitoring, and apps each have clear ownership |
| Teach from the lab | Keep notes simple enough to explain clearly and rebuild later |
| Stay public-safe | Publish architecture, not secrets or raw exports |

## High-Level Layout

```text
Internet
  |
Omada Fusion gateway
  |
Trusted LAN / Servers / IoT / Trusted WiFi / Management
  |
  +-- Proxmox virtualization
  |   +-- Pi-hole primary and secondary DNS with local Unbound
  |   +-- NGINX reverse proxy
  |   +-- Monitoring stack
  |   +-- Media stack
  |   +-- Wiki.js, Glance, and personal apps
  |   +-- Local AI workloads
  |
  +-- Synology NAS
  +-- Rocky Linux ZFS storage server
  +-- Proxmox Backup Server
  +-- Admin workstations and client devices
```

## Main Roles

| Role | Service / Platform | Why It Exists |
|---|---|---|
| Firewall and routing | Omada Fusion | Controls traffic, DHCP, segmentation, and recovery policy |
| DNS | Pi-hole and local Unbound pair | Provides filtering, local names, redundancy, and encrypted upstream forwarding |
| Virtualization | Proxmox | Hosts VMs and lab workloads |
| Shared storage | Synology NAS | Provides stable NAS storage for files, media, and backup targets |
| Linux storage learning | Rocky Linux ZFS server | Gives hands-on ZFS practice outside the NAS appliance |
| VM backups | Proxmox Backup Server | Stores deduplicated VM and container backups |
| Internal routing | NGINX reverse proxy | Gives services clean HTTPS names |
| Selected public access | Cloudflare Tunnel | Publishes only approved applications without broad inbound exposure |
| Observability | Grafana, Prometheus, Loki, exporters | Makes health, metrics, and logs visible |
| Media | Plex, Servarr stack, Tautulli, Tdarr | Handles media streaming, automation, analytics, and transcode workflows |
| Local AI | GPU server, llama.cpp-compatible endpoint, Open WebUI | Keeps AI experimentation private and Linux-first |
| Automation | AWX / Ansible | Centralizes repeatable admin tasks |
| Documentation | Wiki.js and this repo | Keeps public teaching docs separate from private runbooks |

## Hostname Pattern

The real lab uses memorable machine identities and service identities for workloads. Public docs use sanitized examples:

```text
pontus.home.example.com       # example machine identity for a Pi-hole VM
priapus.home.example.com      # example machine identity for a secondary Pi-hole VM
proxy.home.example.com        # example service identity for the reverse proxy
grafana.home.example.com      # example service identity
ai.home.example.com           # example service identity for local AI
```

This keeps the idea visible without publishing the live DNS zone.

## Public vs Private Boundary

| Category | Default Exposure |
|---|---|
| Firewall, DNS, hypervisor, backup server | Private only |
| Monitoring dashboards | Private only |
| Automation controllers | Private only |
| Media front ends | Limited, only when intentionally configured |
| Wiki or portfolio-style content | Public or partial, depending on namespace |
| Personal apps | Private only unless explicitly hardened |

The simplest rule: admin tools stay private, reader-facing or intentionally shared apps can be routed through controlled public access.

## Related Docs

- [Viewer Guide](viewer-guide.md)
- [Current Setup](current-setup.md)
- [Build Your Own Homelab](build-your-own.md)
- [Hardware](hardware.md)
- [Public-Safe Inventory](inventory-public.md)
- [Service Catalog](service-catalog.md)
- [Documentation Index](docs-index.md)
- [Glossary](glossary.md)
- [Core Infrastructure](core-infrastructure.md)
- [Storage and Monitoring](storage-monitoring.md)
- [Apps and AI](apps-and-ai.md)
- [Public-Safe Diagrams](../diagrams/README.md)
- [Service Matrix](service-matrix.md)
- [Documentation Roadmap](roadmap.md)
- [Maintenance Checklist](maintenance-checklist.md)
- [Pre-Publish Review Checklist](pre-publish-review.md)
- [Screenshot Policy](screenshots-policy.md)
- [Learning Paths](learning-paths.md)
