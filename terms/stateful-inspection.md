---
term: Stateful Inspection
slug: stateful-inspection
manual_locked: false
summary: Per SANS, also referred to as dynamic packet filtering. Stateful inspection
  is a firewall architecture that works at the network layer. Unlike static packet
  filtering, which examines a packet based on the information in its header, stateful
  inspection examines not just the header information but also the contents of the
  packet up through the application layer in order to determine more about the packet
  than just information about its source and destination. Per NIST CSRC (NIST SP 800-179,
  NIST SP 800-41 Rev. 1), packet filtering that also tracks the state of connections
  and blocks packets that deviate from the expected state.
aliases: []
related_terms:
- packet
- firewall
- architecture
- network-layer
- static
- information
- header
- application-layer
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-179, NIST SP 800-41 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/stateful_inspection
---

## Summary
Per SANS, also referred to as dynamic packet filtering. Stateful inspection is a firewall architecture that works at the network layer. Unlike static packet filtering, which examines a packet based on the information in its header, stateful inspection examines not just the header information but also the contents of the packet up through the application layer in order to determine more about the packet than just information about its source and destination. Per NIST CSRC (NIST SP 800-179, NIST SP 800-41 Rev. 1), packet filtering that also tracks the state of connections and blocks packets that deviate from the expected state.

## Authoritative Sources
### SANS — SANS Glossary
> "Also referred to as dynamic packet filtering. Stateful inspection is a firewall architecture that works at the network layer. Unlike static packet filtering, which examines a packet based on the information in its header, stateful inspection examines not just the header information but also the contents of the packet up through the application layer in order to determine more about the packet than just information about its source and destination."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### NIST CSRC — NIST CSRC (NIST SP 800-179, NIST SP 800-41 Rev. 1)
> "Packet filtering that also tracks the state of connections and blocks packets that deviate from the expected state."
> Link: https://csrc.nist.gov/glossary/term/stateful_inspection

## Related Terms
- [packet](packet.md)
- [firewall](firewall.md)
- [architecture](architecture.md)
- [network-layer](network-layer.md)
- [static](static.md)
- [information](information.md)
- [header](header.md)
- [application-layer](application-layer.md)
