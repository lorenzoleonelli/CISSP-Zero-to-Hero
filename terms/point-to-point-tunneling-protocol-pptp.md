---
term: Point-to-Point Tunneling Protocol (PPTP)
slug: point-to-point-tunneling-protocol-pptp
summary: 'An Internet client-server protocol (RFC 2637) (originally developed by Ascend
  and Microsoft) that enables a dial-up user to create a virtual extension of the
  dial-up link across a network by tunneling PPP over IP. Tutorial: PPP can encapsulate
  any IPS Network Interface Layer protocol or OSIRM Layer 3 protocol.'
summary_source: IETF RFC 4949
aliases:
- PPTP
related_terms:
- point-to-point-protocol-ppp
- ips-intrusion-prevention-system
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
---

### IETF RFC 4949 — IETF RFC 4949
> (I) An Internet client-server protocol (RFC 2637) (originally developed by Ascend and Microsoft) that enables a dial-up user to create a virtual extension of the dial-up link across a network by tunneling PPP over IP. (See: L2TP.)
>
> Tutorial: PPP can encapsulate any IPS Network Interface Layer protocol or OSIRM Layer 3 protocol. Therefore, PPTP does not specify security services; it depends on protocols above and below it to provide any needed security. PPTP makes it possible to divorce the location of the initial dial-up server (i.e., the PPTP Access Concentrator, the client, which runs on a special-purpose host) from the location at which the dial-up protocol (PPP) connection is terminated and access to the network is provided (i.e., at the PPTP Network Server, which runs on a general-purpose host).
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### SANS — SANS Glossary
> A protocol (set of communication rules) that allows corporations to extend their own corporate network through private "tunnels" over the public Internet.
> Link: https://www.sans.org/security-resources/glossary-of-terms

## Related Terms
- [point-to-point-protocol-ppp](point-to-point-protocol-ppp.md)
- [ips-intrusion-prevention-system](ips-intrusion-prevention-system.md)
