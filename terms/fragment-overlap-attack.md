---
term: Fragment Overlap Attack
slug: fragment-overlap-attack
manual_locked: false
summary: Per SANS, a TCP/IP Fragmentation Attack that is possible because IP allows
  packets to be broken down into fragments for more efficient transport across various
  media. The TCP packet (and its header) are carried in the IP packet. In this attack
  the second fragment contains incorrect offset. When packet is reconstructed, the
  port number will be overwritten.
aliases: []
related_terms:
- tcp-ip
- fragmentation
- attack
- media
- packet
- header
review_status: sourced_draft
review_reasons: []
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
---

## Summary
Per SANS, a TCP/IP Fragmentation Attack that is possible because IP allows packets to be broken down into fragments for more efficient transport across various media. The TCP packet (and its header) are carried in the IP packet. In this attack the second fragment contains incorrect offset. When packet is reconstructed, the port number will be overwritten.

## Authoritative Sources
### SANS — SANS Glossary
> "A TCP/IP Fragmentation Attack that is possible because IP allows packets to be broken down into fragments for more efficient transport across various media. The TCP packet (and its header) are carried in the IP packet. In this attack the second fragment contains incorrect offset. When packet is reconstructed, the port number will be overwritten."
> Link: https://www.sans.org/security-resources/glossary-of-terms

## Related Terms
- [tcp-ip](tcp-ip.md)
- [fragmentation](fragmentation.md)
- [attack](attack.md)
- [media](media.md)
- [packet](packet.md)
- [header](header.md)
