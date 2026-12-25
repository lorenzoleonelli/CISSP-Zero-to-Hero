---
term: Fragment Overlap Attack
slug: fragment-overlap-attack
summary: A TCP/IP Fragmentation Attack that is possible because IP allows packets
  to be broken down into fragments for more efficient transport across various media.
  The TCP packet (and its header) are carried in the IP packet. In this attack the
  second fragment contains incorrect offset.
summary_source: SANS Glossary
aliases: []
related_terms:
- transmission-control-protocol-internet-protocol-tcp-ip
- fragmentation
- transmission-control-protocol-tcp
review_status: sourced
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
---

### SANS — SANS Glossary
> A TCP/IP Fragmentation Attack that is possible because IP allows packets to be broken down into fragments for more efficient transport across various media. The TCP packet (and its header) are carried in the IP packet. In this attack the second fragment contains incorrect offset. When packet is reconstructed, the port number will be overwritten.
> Link: https://www.sans.org/security-resources/glossary-of-terms

## Related Terms
- [transmission-control-protocol-internet-protocol-tcp-ip](transmission-control-protocol-internet-protocol-tcp-ip.md)
- [fragmentation](fragmentation.md)
- [transmission-control-protocol-tcp](transmission-control-protocol-tcp.md)
