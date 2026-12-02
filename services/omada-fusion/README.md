# Omada Fusion Gateway

## Purpose

The Omada Fusion gateway is the homelab's current routing, DHCP, firewall, and network-segmentation control point. It connects the internet edge to the trusted LAN, server, IoT, trusted WiFi, and management networks.

This repository documents the design and lessons, not a raw controller export.

## Why This Matters

A VLAN creates a separate network, but policy determines whether that separation improves privacy. The gateway is where the lab defines which networks can reach private addresses, which service exceptions remain available, and which recovery path stays outside stricter enforcement.

The useful lessons are:

- Put specific service exceptions before broad private-network denies.
- Treat IoT and general WiFi as lower-trust networks.
- Keep management access private and recoverable.
- Redirect ordinary DNS only where the operational benefit outweighs compatibility risk.
- Reflect discovery protocols by use case instead of between every network.
- Export a recovery configuration before and after major changes.

## Where It Fits

```text
Internet
  |
Omada Fusion gateway
  |
Trusted LAN | Servers | IoT | Trusted WiFi | Management
  |
Pi-hole DNS, Proxmox workloads, storage, apps, and clients
```

## Public-Safe Network Roles

| Network Role | Typical Devices | Default Policy Idea |
|---|---|---|
| Trusted LAN | Admin workstations and trusted wired clients | Permit required services; block direct encrypted-DNS bypasses when appropriate |
| Servers | Infrastructure and application workloads | Allow documented dependencies; keep management private |
| IoT | Televisions, speakers, and smart devices | Internet, approved DNS, and narrow service exceptions only |
| Trusted WiFi | Household phones and laptops | Internet plus named services such as media or printing |
| Management | Gateway, switch, hypervisor, and recovery access | Restricted administrator access; exclude from forced DNS redirects |

These are role descriptions, not the live VLAN IDs or address ranges.

## Rule-Ordering Pattern

```text
1. Allow named service exceptions
2. Deny broader private-address access from lower-trust networks
3. Permit normal internet access
```

This ordering keeps required services working while preventing a general path into server and management networks.

## DNS Enforcement Pattern

The current design redirects ordinary DNS from IoT and trusted WiFi to the redundant Pi-hole pair. Trusted LAN, Servers, and Management use the advertised resolvers without forced redirection.

Direct DNS over TLS and DNS over QUIC on port 853 are blocked from client networks before their final internet permits. Known DNS-over-HTTPS endpoints are filtered at Pi-hole. Generic HTTPS remains allowed, so this is practical enforcement rather than a claim that every application-layer bypass is impossible.

## Directional Discovery

Multicast DNS is reflected only for approved use cases:

- Cast and AirPlay from IoT toward trusted clients.
- Print and scan discovery from trusted WiFi toward trusted wired clients.
- KDE Connect between trusted wired and trusted WiFi clients.

Unrelated advertisements such as broad SSH, Samba, FTP, and BitTorrent discovery are not reflected across those boundaries.

## Backup and Recovery Notes

- Export the gateway configuration before and after a policy change.
- Keep the Management network outside forced DNS redirection.
- Test real household exceptions after adding deny rules.
- Preserve the previous discovery policy in a disabled state when a quick rollback is useful.
- Change redundant infrastructure one node at a time.
- Store live exports privately because they can contain sensitive network details.

## Security Notes

- Never publish the gateway controller or management interface to the internet.
- Do not commit controller exports, public addresses, device identifiers, session data, or raw rule payloads.
- Do not treat a different subnet as proof of isolation.
- Avoid broad allow rules between every network.
- Keep a tested administrator recovery path before enabling strict DNS or segmentation policy.

## What Readers Can Learn

- How network roles and firewall order create real policy boundaries.
- Why discovery needs direction and scope.
- Why DNS enforcement should be staged.
- Why privacy controls must preserve availability and recovery.
- Why a gateway backup is sensitive even when it is useful for disaster recovery.

## Related Docs

- [Network Privacy and Segmentation](../../docs/guides/network-privacy-segmentation.md)
- [Network Design](../../docs/network.md)
- [Pi-hole](../pihole/README.md)
- [DNS Flow](../../diagrams/dns-flow.md)
- [Homelab Overview](../../diagrams/homelab-overview.md)
