---
term: data integrity service
slug: data-integrity-service
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), a security service
  that protects against unauthorized changes to data, including both intentional change
  or destruction and accidental change or loss, by ensuring that changes to data are
  detectable. (See: data integrity, checksum, datagram integrity service.) Tutorial:
  A data integrity service can only detect a change and report it to an appropriate
  system entity; changes cannot be prevented unless the system is perfect (error-free)
  and no malicious user has access. However, a system that offers data integrity service
  might also attempt to correct and recover from changes. The ability of this service
  to detect changes is limited by the technology of the mechanisms used to implement
  the service. For example, if the mechanism were a one-bit parity check across each
  entire SDU, then changes to an odd number of bits in an SDU would be detected, but
  changes to an even number of bits would not. Relationship between data integrity
  service and authentication services: Although data integrity service is defined
  separately from data origin authentication service and peer entity authentication
  service, it is closely related to them. Authentication services depend, by definition,
  on companion data integrity services. Data origin authentication service provides
  verification that the identity of the original source of a received data unit is
  as claimed; there can be no such verification if the data unit has been altered.
  Peer entity authentication service provides verification that the identity of a
  peer entity in a current association is as claimed; there can be no such verification
  if the claimed identity has been altered.'
aliases: []
related_terms:
- data-integrity
- checksum
- datagram-integrity-service
- reference
- security-service
- system-entity
- backup
- error
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), a security service that protects against unauthorized changes to data, including both intentional change or destruction and accidental change or loss, by ensuring that changes to data are detectable. (See: data integrity, checksum, datagram integrity service.) Tutorial: A data integrity service can only detect a change and report it to an appropriate system entity; changes cannot be prevented unless the system is perfect (error-free) and no malicious user has access. However, a system that offers data integrity service might also attempt to correct and recover from changes. The ability of this service to detect changes is limited by the technology of the mechanisms used to implement the service. For example, if the mechanism were a one-bit parity check across each entire SDU, then changes to an odd number of bits in an SDU would be detected, but changes to an even number of bits would not. Relationship between data integrity service and authentication services: Although data integrity service is defined separately from data origin authentication service and peer entity authentication service, it is closely related to them. Authentication services depend, by definition, on companion data integrity services. Data origin authentication service provides verification that the identity of the original source of a received data unit is as claimed; there can be no such verification if the data unit has been altered. Peer entity authentication service provides verification that the identity of a peer entity in a current association is as claimed; there can be no such verification if the claimed identity has been altered.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A security service that protects against unauthorized changes to data, including both intentional change or destruction and accidental change or loss, by ensuring that changes to data are detectable. (See: data integrity, checksum, datagram integrity service.) Tutorial: A data integrity service can only detect a change and report it to an appropriate system entity; changes cannot be prevented unless the system is perfect (error-free) and no malicious user has access. However, a system that offers data integrity service might also attempt to correct and recover from changes. The ability of this service to detect changes is limited by the technology of the mechanisms used to implement the service. For example, if the mechanism were a one-bit parity check across each entire SDU, then changes to an odd number of bits in an SDU would be detected, but changes to an even number of bits would not. Relationship between data integrity service and authentication services: Although data integrity service is defined separately from data origin authentication service and peer entity authentication service, it is closely related to them. Authentication services depend, by definition, on companion data integrity services. Data origin authentication service provides verification that the identity of the original source of a received data unit is as claimed; there can be no such verification if the data unit has been altered. Peer entity authentication service provides verification that the identity of a peer entity in a current association is as claimed; there can be no such verification if the claimed identity has been altered."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [data-integrity](data-integrity.md)
- [checksum](checksum.md)
- [datagram-integrity-service](datagram-integrity-service.md)
- [reference](reference.md)
- [security-service](security-service.md)
- [system-entity](system-entity.md)
- [backup](backup.md)
- [error](error.md)
