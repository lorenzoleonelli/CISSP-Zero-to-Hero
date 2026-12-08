---
term: Filtering Router
slug: filtering-router
manual_locked: false
summary: 'Per SANS, an inter-network router that selectively prevents the passage
  of data packets according to a security policy. A filtering router may be used as
  a firewall or part of a firewall. A router usually receives a packet from a network
  and decides where to forward it on a second network. A filtering router does the
  same, but first decides whether the packet should be forwarded at all, according
  to some security policy. The policy is implemented by rules (packet filters) loaded
  into the router. Per IETF RFC 4949 (Informational / Cross-reference), an internetwork
  router that selectively prevents the passage of data packets according to a security
  policy. (See: guard.) Tutorial: A router usually has two or more physical connections
  to networks or other systems; and when the router receives a packet on one of those
  connections, it forwards the packet on a second connection. A filtering router does
  the same; but it first decides, according to some security policy, whether the packet
  should be forwarded at all. The policy is implemented by rules (packet filters)
  loaded into the router. The rules mostly involve values of data packet control fields
  (especially IP source and destination addresses and TCP port numbers) [R2179]. A
  filtering router may be used alone as a simple firewall or be used as a component
  of a more complex firewall.'
aliases: []
related_terms:
- guard
- network
- router
- security-policy
- firewall
- packet
- first
- policy
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, an inter-network router that selectively prevents the passage of data packets according to a security policy. A filtering router may be used as a firewall or part of a firewall. A router usually receives a packet from a network and decides where to forward it on a second network. A filtering router does the same, but first decides whether the packet should be forwarded at all, according to some security policy. The policy is implemented by rules (packet filters) loaded into the router. Per IETF RFC 4949 (Informational / Cross-reference), an internetwork router that selectively prevents the passage of data packets according to a security policy. (See: guard.) Tutorial: A router usually has two or more physical connections to networks or other systems; and when the router receives a packet on one of those connections, it forwards the packet on a second connection. A filtering router does the same; but it first decides, according to some security policy, whether the packet should be forwarded at all. The policy is implemented by rules (packet filters) loaded into the router. The rules mostly involve values of data packet control fields (especially IP source and destination addresses and TCP port numbers) [R2179]. A filtering router may be used alone as a simple firewall or be used as a component of a more complex firewall.

## Authoritative Sources
### SANS — SANS Glossary
> "An inter-network router that selectively prevents the passage of data packets according to a security policy. A filtering router may be used as a firewall or part of a firewall. A router usually receives a packet from a network and decides where to forward it on a second network. A filtering router does the same, but first decides whether the packet should be forwarded at all, according to some security policy. The policy is implemented by rules (packet filters) loaded into the router."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "An internetwork router that selectively prevents the passage of data packets according to a security policy. (See: guard.) Tutorial: A router usually has two or more physical connections to networks or other systems; and when the router receives a packet on one of those connections, it forwards the packet on a second connection. A filtering router does the same; but it first decides, according to some security policy, whether the packet should be forwarded at all. The policy is implemented by rules (packet filters) loaded into the router. The rules mostly involve values of data packet control fields (especially IP source and destination addresses and TCP port numbers) [R2179]. A filtering router may be used alone as a simple firewall or be used as a component of a more complex firewall."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [guard](guard.md)
- [network](network.md)
- [router](router.md)
- [security-policy](security-policy.md)
- [firewall](firewall.md)
- [packet](packet.md)
- [first](first.md)
- [policy](policy.md)
