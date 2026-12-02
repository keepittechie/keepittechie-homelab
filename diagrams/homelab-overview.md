# Homelab Overview Diagram

This diagram shows the public-safe high-level architecture of the KeepItTechie homelab. It focuses on service roles and traffic flow without exposing real public domains, real public IP addresses, exact host addresses, credentials, or raw exports.

## Diagram

```mermaid
flowchart TD
    Internet[Internet] --> Gateway[Omada Fusion Gateway]
    Gateway --> Networks[Trusted LAN / Servers / IoT<br/>Trusted WiFi / Management]
    Internet --> Access[Cloudflare Tunnel<br/>selected public apps only]

    Networks --> DNS[DNS Layer<br/>Pi-hole Pair + Local Unbound]
    Networks --> Virt[Virtualization Layer<br/>Proxmox]
    Networks --> Storage[Storage Layer]
    Networks --> Monitoring[Monitoring Layer]
    Networks --> Clients[Admin Workstations<br/>and Client Devices]

    DNS --> LocalRecords[Local DNS Records<br/>home.example.com]
    DNS --> Filtering[DNS Filtering]
    DNS --> Encrypted[Authenticated DNS over TLS<br/>Quad9]

    Virt --> Docker[Docker / App Hosts]
    Virt --> Media[Media Services]
    Virt --> AI[Local AI Layer]
    Virt --> Apps[Personal Apps]
    Virt --> Docs[Documentation]
    Virt --> Automation[Automation Layer]

    Docker --> Proxy[NGINX Reverse Proxy<br/>proxy.home.example.com]
    Docker --> Dashboard[Dashboard<br/>dashboard.home.example.com]

    Storage --> NAS[Synology NAS<br/>nas.home.example.com]
    Storage --> ZFS[Linux ZFS Storage]
    Storage --> PBS[Proxmox Backup Server]

    Monitoring --> Grafana[Grafana<br/>grafana.home.example.com]
    Monitoring --> Metrics[Prometheus + Exporters]
    Monitoring --> Logs[Loki + Promtail]

    Media --> Plex[Plex]
    Media --> AutomationApps[Servarr-style Apps]
    Media --> Transcode[Tdarr / Transcode Jobs]

    AI --> WebUI[Open WebUI<br/>ai.home.example.com]
    AI --> Endpoint[OpenAI-Compatible API]
    AI --> Models[Local Model Storage]

    Apps --> Finance[FinanceHQ]
    Apps --> Career[CareerFill]

    Docs --> Wiki[Wiki.js]
    Automation --> AWX[AWX / Ansible]

    Proxy --> InternalWeb[Private Internal Web Apps]
    Access --> SelectedPublic[Selected Public Apps Only]
```

## How to Read This

Start at the top and follow traffic inward. Omada Fusion is the routing, DHCP, segmentation, and firewall-policy point. Pi-hole and local Unbound handle internal and encrypted upstream DNS, while Proxmox hosts most workloads. Cloudflare Tunnel is a separate exception for selected public applications, not a general path into the private network.

The lower layers show service categories rather than exact machine details. This keeps the diagram useful for learning while avoiding a public map of private infrastructure.

## Public-Safe Notes

- DNS names use examples such as `home.example.com`, `proxy.home.example.com`, and `grafana.home.example.com`.
- Networks are described by role instead of publishing live subnets or VLAN IDs.
- Real public domains, public IP addresses, account IDs, credentials, certificate paths, and production exports are intentionally omitted.
- Role labels are used when exact host identity does not help readers understand the architecture.
