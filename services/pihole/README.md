# Pi-hole

## Purpose

Pi-hole provides local DNS, filtering, and client-policy visibility. The lab runs a primary and secondary resolver on different Proxmox hosts so DNS survives maintenance or failure of one host.

Each Pi-hole sends permitted public lookups to a local Unbound instance. Unbound forwards those queries to Quad9 over authenticated DNS over TLS, keeping routine upstream DNS out of plaintext on the ISP link.

## Where It Fits

```text
Gateway DHCP advertises both resolvers
  |
Pi-hole primary or secondary
  |-- local records
  |-- blocked domains
  +-- local Unbound
        |
        +-- authenticated DNS over TLS to Quad9
```

Pi-hole is not the firewall. The Omada Fusion gateway controls routing, segmentation, DNS redirection, and encrypted-DNS egress policy.

## Public-Safe Runtime

| Field | Value |
|---|---|
| Primary example | `pihole1.home.example.com` |
| Secondary example | `pihole2.home.example.com` |
| Placement | Separate Proxmox hosts |
| Upstream path | Local Unbound to authenticated Quad9 DNS over TLS |
| Public access | None |

## Client Policy

- DHCP advertises both local resolvers.
- IoT and trusted WiFi ordinary DNS is redirected to the pair.
- Trusted LAN and Management retain an explicit recovery path rather than universal forced redirection.
- Client networks cannot use direct DNS over TLS or DNS over QUIC.
- Maintained filtering covers known DNS-over-HTTPS endpoints, with the limitation that generic HTTPS cannot be perfectly identified.

This scoped design replaced an earlier universal Pi-hole-only policy that was too disruptive for household clients.

## Responsibilities

- Resolve internal service names.
- Filter unwanted and known encrypted-DNS destinations.
- Provide query visibility without publishing live logs.
- Keep DNS available across virtualization-host maintenance.
- Forward public queries through local validating resolvers and encrypted transport.

## Backup and Restore

- Export Pi-hole settings after meaningful blocklist, allowlist, or local-record changes.
- Keep real exports private.
- Test each resolver independently before changing the other.
- Verify DHCP still advertises both resolvers after restore.
- Verify local names, blocked names, DNSSEC behavior, and encrypted upstream connectivity.

## Security Notes

- Never expose the Pi-hole administration interface publicly.
- Keep authentication enabled.
- Keep live query logs, client names, local zones, API keys, and upstream credentials private.
- DNS filtering complements firewall segmentation; it does not replace it.
- Encrypted DNS hides routine query contents from the ISP, not destination IPs or traffic metadata.

## Related Docs

- [DNS Flow](../../diagrams/dns-flow.md)
- [Homelab DNS and Pi-hole](../../docs/guides/dns-pihole.md)
- [Network Privacy and Segmentation](../../docs/guides/network-privacy-segmentation.md)
- [Omada Fusion](../omada-fusion/README.md)
- [Sanitized local DNS CSV](../../examples/pihole/local-dns-records.example.csv)
