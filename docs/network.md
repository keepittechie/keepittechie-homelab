# Network Design

The network is built around an Omada Fusion gateway, redundant local DNS, readable service names, and role-based segmentation. Public examples use `home.example.com` and role labels instead of the live address plan.

For visual references, see the [DNS flow diagram](../diagrams/dns-flow.md), [homelab overview](../diagrams/homelab-overview.md), and [Network Privacy and Segmentation guide](guides/network-privacy-segmentation.md).

## Core Flow

```text
Client device
  |
Omada Fusion gateway and firewall policy
  |
Pi-hole primary or secondary
  |
Local Unbound
  |
Authenticated DNS over TLS to Quad9
```

Internal web applications use service identities through the reverse proxy:

```text
service.home.example.com
  |
NGINX reverse proxy
  |
Approved application backend
```

## Network Roles

| Role | Purpose | Default Policy |
|---|---|---|
| Trusted LAN | Administrative workstations and trusted wired clients | Broadest private access, still governed by explicit rules |
| Servers | Hypervisors, infrastructure, and application workloads | Required service paths and controlled egress |
| IoT | Televisions, assistants, and low-trust devices | Internet access plus narrowly approved internal services |
| Trusted WiFi | Household computers and phones | Normal client access without infrastructure administration |
| Management | Gateway, switch, access point, and recovery administration | Restricted recovery path; never public |

No additional subnet is required merely to improve privacy. The existing roles provide useful boundaries when policy is ordered correctly.

## DNS Strategy

| Layer | Responsibility |
|---|---|
| Gateway DHCP | Advertise both local resolvers |
| Pi-hole pair | Local records, filtering, query policy, and availability |
| Local Unbound on each resolver | Validate and forward permitted public queries |
| Quad9 over authenticated TLS | Encrypted upstream resolution |

The two DNS resolvers run on different virtualization hosts. This keeps routine name resolution available during maintenance of either host.

Ordinary port 53 traffic from IoT and trusted WiFi is redirected to the approved DNS pair. Direct DNS over TLS and DNS over QUIC are blocked from client networks. Known DNS-over-HTTPS destinations are filtered, but generic HTTPS cannot be perfectly classified; hardcoded or previously unknown DoH endpoints remain a limitation.

## Firewall Order

Rule order matters:

1. Permit the exact cross-network services that are needed.
2. Permit the approved DNS path.
3. Redirect ordinary DNS only on the intended client networks.
4. Deny other private-network destinations.
5. Permit internet egress.

Putting a broad private-network deny before required exceptions will break services even when those services are otherwise configured correctly.

## Directional Discovery

Multicast discovery is reflected only where a feature needs it:

- Cast and AirPlay discovery can travel from IoT toward trusted clients.
- Print and scan discovery can travel from trusted WiFi toward trusted wired devices.
- KDE Connect discovery can travel between trusted wired and trusted WiFi clients.

This is safer than bridging every multicast announcement between every network.

## ISP Visibility

Encrypted DNS prevents routine plaintext upstream DNS questions from being visible to the ISP. It does not hide destination IP addresses, connection timing, duration, traffic volume, or every hostname signal. A network-wide VPN would shift that visibility to the VPN provider; this design intentionally does not deploy one.

## Public Access Pattern

Cloudflare Tunnel is used for selected public services only. Administrative interfaces, storage, monitoring, DNS, and management stay private.

## Troubleshooting Checklist

1. Confirm the client received both approved DNS resolvers.
2. Confirm the local record resolves to the intended private service identity.
3. Confirm the gateway rule order permits the required path.
4. Confirm DNS redirection or encrypted-DNS blocking is scoped to the intended network.
5. Confirm the reverse proxy can reach the backend.
6. Confirm the service is listening and healthy.
7. Use the Management path for recovery instead of weakening policy globally.

## Public Repo Boundary

Do not commit raw gateway exports, switch backups, full DNS zones, VPN configurations, public IPs, client identifiers, or screenshots that reveal live policy.

## Related Docs

- [Network Privacy and Segmentation](guides/network-privacy-segmentation.md)
- [Homelab DNS and Pi-hole](guides/dns-pihole.md)
- [Omada Fusion](../services/omada-fusion/README.md)
- [Pi-hole](../services/pihole/README.md)
- [Legacy pfSense design reference](../services/pfsense/README.md)
