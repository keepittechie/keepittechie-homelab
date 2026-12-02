# Network Privacy and Segmentation

This guide explains how the KeepItTechie homelab reduced what the ISP and lower-trust devices can observe without pretending the network became anonymous or making the household unreliable.

It is a public-safe explanation of a verified production change. Exact addresses, VLAN IDs, device identities, controller exports, and private DNS names are intentionally omitted.

## Start With the Threat Model

“More privacy” can describe several different goals:

- Stop the ISP from reading plaintext DNS questions.
- Stop smart devices from browsing private networks.
- Stop clients from bypassing the approved DNS path.
- Keep management interfaces away from ordinary clients.
- Preserve media, printing, Cast, and other household workflows.

One control does not solve all five problems. The design needs layers and explicit tradeoffs.

## Current Public-Safe Architecture

```text
Trusted LAN ----\
Servers ---------\
IoT --------------> Omada Fusion gateway ---> Internet
Trusted WiFi -----/          |
Management ------/           +--> Pi-hole primary + local Unbound
                              +--> Pi-hole secondary + local Unbound
                                      |
                              authenticated DNS over TLS
                                      |
                                    Quad9
```

The network already had separate trusted LAN, server, IoT, trusted WiFi, and management roles. No larger subnet or additional VLAN was needed. The improvement came from better policy between the existing networks.

## Layer 1: Redundant Filtered DNS

Clients receive two Pi-hole resolvers. Each Pi-hole sends permitted queries to a local Unbound instance. The two resolvers run on different virtualization hosts so one host can be maintained without removing DNS for the household.

The maintenance rule is simple:

1. Change the secondary resolver.
2. Validate public, private, and DNSSEC behavior.
3. Change the primary resolver.
4. Repeat the validation.

Do not change both resolvers at once.

## Layer 2: Authenticated Upstream DNS

Each Unbound instance forwards upstream queries to Quad9 using authenticated DNS over TLS on TCP 853.

```text
Client
  -> Pi-hole
  -> local Unbound
  -> authenticated TLS
  -> Quad9
```

This prevents routine plaintext upstream DNS from being exposed to the ISP. It does not hide destination IP addresses, timing, duration, traffic volume, or every possible hostname signal. Quad9 becomes the resolver trust point.

The lesson is:

> Encryption moves trust. It does not eliminate trust.

## Layer 3: Named Exceptions Before Private Denies

The gateway keeps narrow exceptions for services the household uses, then denies broader private-address access from IoT and trusted WiFi.

```text
1. Approved DNS, media, printing, and test-service exceptions
2. Private-address deny boundary
3. Final internet permit
```

This means a phone can reach an approved media service without gaining general access to the server or management networks. The rule order is as important as the rule contents.

## Layer 4: Directional Discovery

Broad multicast reflection can quietly reconnect networks that were meant to be separate. The current design reflects only the discovery paths that serve a real use case:

| Use Case | Service Side | Client Side |
|---|---|---|
| Cast and AirPlay | IoT | Trusted LAN and trusted WiFi |
| Print and scan | Trusted WiFi | Trusted LAN |
| KDE Connect | Trusted LAN and trusted WiFi | Trusted LAN and trusted WiFi |

Unrelated service advertisements are not reflected broadly.

The useful question is not whether multicast DNS is universally good or bad. Ask which service needs discovery, where the service lives, and which clients should see it.

## Layer 5: Scoped DNS Redirection

The gateway redirects ordinary port 53 DNS from IoT and trusted WiFi to the Pi-hole pair. A device that tries to use a hardcoded public resolver still follows the local filtered DNS path.

The redirect is deliberately not network-wide:

- Trusted LAN uses the advertised Pi-hole addresses without forced redirection.
- Servers use the advertised resolvers without forced redirection.
- Management remains outside the redirect as the emergency recovery path.

This scope came from experience: a previous universal Pi-hole-only policy disrupted household internet access. Stricter is not safer when it removes the recovery path or breaks required clients.

## Layer 6: Encrypted-DNS Bypass Resistance

The client networks block direct DNS over TLS and DNS over QUIC on TCP and UDP 853. Both Pi-hole replicas also use a maintained list of known DNS-over-HTTPS endpoints.

This is strong practical enforcement, but it is not perfect application control. An application may use an unknown endpoint or a hardcoded IP over ordinary HTTPS. Blocking all TCP 443 would break the web rather than solve the privacy problem.

## What the ISP Can Still See

| Information | Normal Visibility After These Changes |
|---|---|
| Plaintext upstream DNS questions | Hidden by authenticated DNS over TLS |
| HTTPS page contents | Encrypted |
| Destination IP addresses | Still visible |
| Connection timing and duration | Still visible |
| Approximate traffic volume | Still visible |
| Every hostname | Reduced, but not guaranteed hidden in every protocol path |

A network-wide VPN could hide more destination relationships from the ISP, but it would move that visibility to the VPN provider. It can also affect media access, tunnels, streaming, latency, and troubleshooting. No network-wide VPN is part of the current design.

## Safe Rollout Pattern

1. Export the gateway configuration.
2. Preserve a management recovery path.
3. Change the secondary DNS server first.
4. Verify public DNS, local DNS, valid DNSSEC, and deliberately broken DNSSEC behavior.
5. Change and verify the primary DNS server.
6. Add named service exceptions before broad deny rules.
7. Test real household workflows from the networks that use them.
8. Apply DNS redirection to one client network at a time.
9. Export the final gateway state and document remaining limitations.

Recoverability is part of security.

## Verification Checklist

- [ ] Both resolvers answer public and private names.
- [ ] Valid DNSSEC succeeds and a deliberately broken domain fails.
- [ ] Each resolver uses authenticated upstream DNS.
- [ ] Trusted WiFi reaches normal public HTTPS.
- [ ] Approved media and printing exceptions still work.
- [ ] Trusted WiFi and IoT cannot browse Management.
- [ ] Management can still reach the gateway.
- [ ] Hardcoded port 53 requests on enforced networks return the local resolver's answer.
- [ ] Direct TCP and UDP 853 fail on the intended client networks.
- [ ] Known DoH endpoints are blocked without breaking normal DNS.
- [ ] The final configuration export is stored privately.

## What This Design Does Not Claim

- It does not make the network anonymous.
- It does not block every unknown DoH endpoint.
- It does not force Servers or Management through DNS redirection.
- It does not require another subnet merely for appearance.
- It does not replace endpoint security or application permissions.
- It does not make a VPN provider inherently more trustworthy than an ISP.

## Related Docs

- [Omada Fusion Gateway](../../services/omada-fusion/README.md)
- [Pi-hole](../../services/pihole/README.md)
- [Network Design](../network.md)
- [DNS Flow](../../diagrams/dns-flow.md)
- [Homelab Overview](../../diagrams/homelab-overview.md)
