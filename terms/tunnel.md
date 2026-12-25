---
term: tunnel
slug: tunnel
summary: 'A communication channel created in a computer network by encapsulating (i.e.,
  layering) a communication protocol''s data packets in (i.e., above) a second protocol
  that normally would be carried above, or at the same layer as, the first one. Tutorial:
  Tunneling can involve almost any two IPS protocol layers.'
summary_source: IETF RFC 4949
aliases: []
related_terms:
- computer-network
- ips-intrusion-prevention-system
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: Huntress
  ref: Huntress Cybersecurity 101
  url: https://www.huntress.com/cybersecurity-education/cybersecurity-101
---

### IETF RFC 4949 — IETF RFC 4949
> 1. (I) A communication channel created in a computer network by encapsulating (i.e., layering) a communication protocol's data packets in (i.e., above) a second protocol that normally would be carried above, or at the same layer as, the first one. (See: L2TP, tunnel mode, VPN. Compare: covert channel.)
>
> Tutorial: Tunneling can involve almost any two IPS protocol layers. For example, a TCP connection between two hosts could conceivably be carried above SMTP (i.e., in SMTP messages) as a covert channel to evade access controls that a security gateway applies to the normal TCP layer that is below SMTP.
>
> Usually, however, a tunnel is a logical point-to-point link -- i.e., an OSIRM Layer 2 connection -- created by encapsulating the Layer 2 protocol in one of the following three types of IPS protocols: (a) an IPS Transport-Layer protocol (such as TCP), (b) an IPS Network-Layer or Internet-Layer protocol (such as IP), or
>
> (c) another Layer 2 protocol. In many cases, the encapsulation is accomplished with an extra, intermediate protocol (i.e., a "tunneling protocol"; e.g., L2TP) that is layered below the tunneled Layer 2 protocol and above the encapsulating protocol.
>
> Tunneling can be used to move data between computers that use a protocol not supported by the network connecting them. Tunneling also can enable a computer network to use the services of a second network as though the second network were a set of point-to-point links between the first network's nodes. (See: VPN.)
>
> 2. (O) /SET/ The name of a SET private extension that indicates whether the CA or the payment gateway supports passing encrypted messages to the cardholder through the merchant. If so, the extension lists OIDs of symmetric encryption algorithms that are supported.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### SANS — SANS Glossary
> A communication channel created in a computer network by encapsulating a communication protocol's data packets in (on top of) a second protocol that normally would be carried above, or at the same layer as, the first one. Most often, a tunnel is a logical point-to-point link - i.e., an OSI layer 2 connection - created by encapsulating the layer 2 protocol in a transport protocol (such as TCP), in a network or inter-network layer protocol (such as IP), or in another link layer protocol. Tunneling can move data between computers that use a protocol not supported by the network connecting them.
> Link: https://www.sans.org/security-resources/glossary-of-terms

### Huntress — Huntress Cybersecurity 101
> In cybersecurity, a tunnel is a secure, encrypted connection that lets data be transmitted privately over an untrusted network.
> Link: https://www.huntress.com/cybersecurity-education/cybersecurity-101

## Related Terms
- [computer-network](computer-network.md)
- [ips-intrusion-prevention-system](ips-intrusion-prevention-system.md)
