---
term: Fragment Overlap Attack
slug: fragment-overlap-attack
manual_locked: false
summary: A TCP/IP Fragmentation Attack that is possible because IP allows packets
  to be broken down into fragments for more efficient transport across various media.
  The TCP packet (and its header) are carried in the IP packet. In this attack the
  second fragment contains incorrect offset.
summary_source: SANS Glossary
aliases: []
related_terms:
- tcp-ip
- fragmentation
- packet
- header
- transmission-control-protocol-tcp
review_status: sourced_draft
review_reasons: []
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
---

### SANS — SANS Glossary
> "A TCP/IP Fragmentation Attack that is possible because IP allows packets to be broken down into fragments for more efficient transport across various media. The TCP packet (and its header) are carried in the IP packet. In this attack the second fragment contains incorrect offset. When packet is reconstructed, the port number will be overwritten."
> Link: https://www.sans.org/security-resources/glossary-of-terms

## Related Terms
- [tcp-ip](tcp-ip.md)
- [fragmentation](fragmentation.md)
- [packet](packet.md)
- [header](header.md)
- [transmission-control-protocol-tcp](transmission-control-protocol-tcp.md)
