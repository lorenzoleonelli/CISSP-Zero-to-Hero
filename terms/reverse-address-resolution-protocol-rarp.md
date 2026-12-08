---
term: Reverse Address Resolution Protocol (RARP)
slug: reverse-address-resolution-protocol-rarp
manual_locked: false
summary: Per SANS, rARP (Reverse Address Resolution Protocol) is a protocol by which
  a physical machine in a local area network can request to learn its IP address from
  a gateway server's Address Resolution Protocol table or cache. A network administrator
  creates a table in a local area network's gateway router that maps the physical
  machine (or Media Access Control - MAC address) addresses to corresponding Internet
  Protocol addresses. When a new machine is set up, its RARP client program requests
  from the RARP server on the router to be sent its IP address. Assuming that an entry
  has been set up in the router table, the RARP server will return the IP address
  to the machine which can store it for future use.
aliases:
- Reverse Address Resolution Protocol
- RARP
related_terms:
- protocol
- lan
- ip-address
- gateway
- server
- address-resolution-protocol-arp
- cache
- network-administrator
review_status: sourced_draft
review_reasons: []
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
---

## Summary
Per SANS, rARP (Reverse Address Resolution Protocol) is a protocol by which a physical machine in a local area network can request to learn its IP address from a gateway server's Address Resolution Protocol table or cache. A network administrator creates a table in a local area network's gateway router that maps the physical machine (or Media Access Control - MAC address) addresses to corresponding Internet Protocol addresses. When a new machine is set up, its RARP client program requests from the RARP server on the router to be sent its IP address. Assuming that an entry has been set up in the router table, the RARP server will return the IP address to the machine which can store it for future use.

## Authoritative Sources
### SANS — SANS Glossary
> "RARP (Reverse Address Resolution Protocol) is a protocol by which a physical machine in a local area network can request to learn its IP address from a gateway server's Address Resolution Protocol table or cache. A network administrator creates a table in a local area network's gateway router that maps the physical machine (or Media Access Control - MAC address) addresses to corresponding Internet Protocol addresses. When a new machine is set up, its RARP client program requests from the RARP server on the router to be sent its IP address. Assuming that an entry has been set up in the router table, the RARP server will return the IP address to the machine which can store it for future use."
> Link: https://www.sans.org/security-resources/glossary-of-terms

## Related Terms
- [protocol](protocol.md)
- [lan](lan.md)
- [ip-address](ip-address.md)
- [gateway](gateway.md)
- [server](server.md)
- [address-resolution-protocol-arp](address-resolution-protocol-arp.md)
- [cache](cache.md)
- [network-administrator](network-administrator.md)
