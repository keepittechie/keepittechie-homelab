# DNS Flow Diagram

This diagram shows the sanitized current path from client DHCP through redundant Pi-hole and local Unbound to authenticated upstream DNS.

## Diagram

```mermaid
flowchart TD
    Gateway[Omada Fusion DHCP and scoped DNS policy]
    Wired[Trusted LAN]
    Wifi[Trusted WiFi]
    IoT[IoT]
    Mgmt[Management recovery path]
    Primary[Pi-hole Primary]
    Secondary[Pi-hole Secondary]
    U1[Local Unbound]
    U2[Local Unbound]
    Local[Local DNS records]
    Filter[Filtering and known DoH policy]
    Quad9[Quad9 authenticated DNS over TLS]

    Gateway --> Wired
    Gateway --> Wifi
    Gateway --> IoT
    Gateway --> Mgmt
    Wired --> Primary
    Wired -. fallback .-> Secondary
    Wifi --> Primary
    Wifi -. redirected or fallback .-> Secondary
    IoT --> Primary
    IoT -. redirected or fallback .-> Secondary
    Mgmt --> Primary
    Mgmt -. recovery without forced redirect .-> Secondary
    Primary --> Local
    Secondary --> Local
    Primary --> Filter
    Secondary --> Filter
    Primary --> U1
    Secondary --> U2
    U1 --> Quad9
    U2 --> Quad9
```

## How to Read This

DHCP advertises both local resolvers. Each resolver can answer local names, apply filtering, and independently forward permitted public queries through local Unbound. The encrypted upstream link protects routine DNS contents from passive ISP observation.

Ordinary DNS redirection is limited to IoT and trusted WiFi. Management remains the recovery path. Direct encrypted-DNS protocols from client networks are restricted separately, while known DNS-over-HTTPS destinations are filtered at Pi-hole.

## Public-Safe Notes

- No live IP addresses, VLAN IDs, client names, credentials, or raw policy expressions are shown.
- The design does not claim to hide destination IP addresses, timing, duration, or traffic volume from the ISP.
- Generic HTTPS means unknown or hardcoded-IP DNS-over-HTTPS endpoints cannot be perfectly blocked.
