---
term: selective-field integrity
slug: selective-field-integrity
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), a data integrity service
  that preserves integrity for one or more parts (i.e., fields) of each packet. (See:
  selective-field confidentiality.) Tutorial: Data integrity service may be implemented
  in a protocol to protect the SDU part of packets, the PCI part, or both. - SDU protection:
  When service is provided for SDUs, it usually is applied to entire SDUs, but it
  might be applied only to parts of SDUs in some situations. For example, an IPS Application-Layer
  protocol might need protection of only part of each packet, and this might enable
  faster processing. - PCI protection: To prevent active wiretapping, it might be
  desirable to apply data integrity service to the entire PCI, but some PCI fields
  in some protocols need to be mutable in transit. For example, the "Time to Live"
  field in IPv4 is changed each time a packet passes through a router in the Internet
  Layer. Thus, the value that the field will have when the packet arrives at its destination
  is not predictable by the sender and cannot be included in a checksum computed by
  the sender. (See: Authentication Header.).'
aliases: []
related_terms:
- selective-field-confidentiality
- authentication-header-ah
- reference
- data-integrity-service
- integrity
- packet
- protocol
- protection
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), a data integrity service that preserves integrity for one or more parts (i.e., fields) of each packet. (See: selective-field confidentiality.) Tutorial: Data integrity service may be implemented in a protocol to protect the SDU part of packets, the PCI part, or both. - SDU protection: When service is provided for SDUs, it usually is applied to entire SDUs, but it might be applied only to parts of SDUs in some situations. For example, an IPS Application-Layer protocol might need protection of only part of each packet, and this might enable faster processing. - PCI protection: To prevent active wiretapping, it might be desirable to apply data integrity service to the entire PCI, but some PCI fields in some protocols need to be mutable in transit. For example, the "Time to Live" field in IPv4 is changed each time a packet passes through a router in the Internet Layer. Thus, the value that the field will have when the packet arrives at its destination is not predictable by the sender and cannot be included in a checksum computed by the sender. (See: Authentication Header.).

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A data integrity service that preserves integrity for one or more parts (i.e., fields) of each packet. (See: selective-field confidentiality.) Tutorial: Data integrity service may be implemented in a protocol to protect the SDU part of packets, the PCI part, or both. - SDU protection: When service is provided for SDUs, it usually is applied to entire SDUs, but it might be applied only to parts of SDUs in some situations. For example, an IPS Application-Layer protocol might need protection of only part of each packet, and this might enable faster processing. - PCI protection: To prevent active wiretapping, it might be desirable to apply data integrity service to the entire PCI, but some PCI fields in some protocols need to be mutable in transit. For example, the "Time to Live" field in IPv4 is changed each time a packet passes through a router in the Internet Layer. Thus, the value that the field will have when the packet arrives at its destination is not predictable by the sender and cannot be included in a checksum computed by the sender. (See: Authentication Header.)"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [selective-field-confidentiality](selective-field-confidentiality.md)
- [authentication-header-ah](authentication-header-ah.md)
- [reference](reference.md)
- [data-integrity-service](data-integrity-service.md)
- [integrity](integrity.md)
- [packet](packet.md)
- [protocol](protocol.md)
- [protection](protection.md)
