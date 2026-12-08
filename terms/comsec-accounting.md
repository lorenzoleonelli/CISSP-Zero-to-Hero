---
term: COMSEC accounting
slug: comsec-accounting
manual_locked: false
summary: 'Per IETF RFC 4949 (Other / Non-security term), /U.S. Government/ The process
  of creating, collecting, and maintaining data records that describe the status and
  custody of designated items of COMSEC material. (See: accounting legend code.) Tutorial:
  Almost any secure information system needs to record a security audit trail, but
  a system that manages COMSEC material needs to record additional data about the
  status and custody of COMSEC items. - COMSEC tracking: The process of automatically
  collecting, recording, and managing information that describes the status of designated
  items of COMSEC material at all times during each product''s lifecycle. - COMSEC
  controlling: The process of supplementing tracking data with custody data, which
  consists of explicit acknowledgements of system entities that they (a) have received
  specific COMSEC items and (b) are responsible for preventing exposure of those items.
  For example, a key management system that serves a large customer base needs to
  record tracking data for the same reasons that a national parcel delivery system
  does, i.e., to answer the question "Where is that thing now?". If keys are encrypted
  immediately upon generation and handled only in BLACK form between the point of
  generation and the point of use, then tracking may be all that is needed. However,
  in cases where keys are handled at least partly in RED form and are potentially
  subject to exposure, then tracking needs to be supplemented by controlling. Data
  that is used purely for tracking need be retained only temporarily, until an item''s
  status changes. Data that is used for controlling is retained indefinitely to ensure
  accountability and support compromise recovery.'
aliases: []
related_terms:
- accounting-legend-code
- negative-control-security
- process
- records
- comsec-material
- information-system
- security-audit-trail
- backup
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Other / Non-security term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Other / Non-security term), /U.S. Government/ The process of creating, collecting, and maintaining data records that describe the status and custody of designated items of COMSEC material. (See: accounting legend code.) Tutorial: Almost any secure information system needs to record a security audit trail, but a system that manages COMSEC material needs to record additional data about the status and custody of COMSEC items. - COMSEC tracking: The process of automatically collecting, recording, and managing information that describes the status of designated items of COMSEC material at all times during each product's lifecycle. - COMSEC controlling: The process of supplementing tracking data with custody data, which consists of explicit acknowledgements of system entities that they (a) have received specific COMSEC items and (b) are responsible for preventing exposure of those items. For example, a key management system that serves a large customer base needs to record tracking data for the same reasons that a national parcel delivery system does, i.e., to answer the question "Where is that thing now?". If keys are encrypted immediately upon generation and handled only in BLACK form between the point of generation and the point of use, then tracking may be all that is needed. However, in cases where keys are handled at least partly in RED form and are potentially subject to exposure, then tracking needs to be supplemented by controlling. Data that is used purely for tracking need be retained only temporarily, until an item's status changes. Data that is used for controlling is retained indefinitely to ensure accountability and support compromise recovery.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Other / Non-security term)
> "/U.S. Government/ The process of creating, collecting, and maintaining data records that describe the status and custody of designated items of COMSEC material. (See: accounting legend code.) Tutorial: Almost any secure information system needs to record a security audit trail, but a system that manages COMSEC material needs to record additional data about the status and custody of COMSEC items. - COMSEC tracking: The process of automatically collecting, recording, and managing information that describes the status of designated items of COMSEC material at all times during each product's lifecycle. - COMSEC controlling: The process of supplementing tracking data with custody data, which consists of explicit acknowledgements of system entities that they (a) have received specific COMSEC items and (b) are responsible for preventing exposure of those items. For example, a key management system that serves a large customer base needs to record tracking data for the same reasons that a national parcel delivery system does, i.e., to answer the question "Where is that thing now?". If keys are encrypted immediately upon generation and handled only in BLACK form between the point of generation and the point of use, then tracking may be all that is needed. However, in cases where keys are handled at least partly in RED form and are potentially subject to exposure, then tracking needs to be supplemented by controlling. Data that is used purely for tracking need be retained only temporarily, until an item's status changes. Data that is used for controlling is retained indefinitely to ensure accountability and support compromise recovery."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [accounting-legend-code](accounting-legend-code.md)
- [negative-control-security](negative-control-security.md)
- [process](process.md)
- [records](records.md)
- [comsec-material](comsec-material.md)
- [information-system](information-system.md)
- [security-audit-trail](security-audit-trail.md)
- [backup](backup.md)
