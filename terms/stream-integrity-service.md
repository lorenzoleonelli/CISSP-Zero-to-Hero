---
term: stream integrity service
slug: stream-integrity-service
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), a data integrity service
  that preserves integrity for a sequence of data packets, including both (a) bit-by-bit
  datagram integrity of each individual packet in the set and (b) packet-by- packet
  sequential integrity of the set as a whole. (See: data integrity. Compare: datagram
  integrity service.) Tutorial: Some internetwork applications need only datagram
  integrity, but others require that an entire stream of packets be protected against
  insertion, reordering, deletion, and delay: - "Insertion": The destination receives
  an additional packet that was not sent by the source. - "Reordering": The destination
  receives packets in a different order than that in which they were sent by the source.
  - "Deletion": A packet sent by the source is not ever delivered to the intended
  destination. - "Delay": A packet is detained for some period of time at a relay,
  thus hampering and postponing the packet''s normal timely delivery from source to
  destination.'
aliases: []
related_terms:
- data-integrity
- datagram-integrity-service
- reference
- data-integrity-service
- integrity
- sequence
- datagram
- individual
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), a data integrity service that preserves integrity for a sequence of data packets, including both (a) bit-by-bit datagram integrity of each individual packet in the set and (b) packet-by- packet sequential integrity of the set as a whole. (See: data integrity. Compare: datagram integrity service.) Tutorial: Some internetwork applications need only datagram integrity, but others require that an entire stream of packets be protected against insertion, reordering, deletion, and delay: - "Insertion": The destination receives an additional packet that was not sent by the source. - "Reordering": The destination receives packets in a different order than that in which they were sent by the source. - "Deletion": A packet sent by the source is not ever delivered to the intended destination. - "Delay": A packet is detained for some period of time at a relay, thus hampering and postponing the packet's normal timely delivery from source to destination.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A data integrity service that preserves integrity for a sequence of data packets, including both (a) bit-by-bit datagram integrity of each individual packet in the set and (b) packet-by- packet sequential integrity of the set as a whole. (See: data integrity. Compare: datagram integrity service.) Tutorial: Some internetwork applications need only datagram integrity, but others require that an entire stream of packets be protected against insertion, reordering, deletion, and delay: - "Insertion": The destination receives an additional packet that was not sent by the source. - "Reordering": The destination receives packets in a different order than that in which they were sent by the source. - "Deletion": A packet sent by the source is not ever delivered to the intended destination. - "Delay": A packet is detained for some period of time at a relay, thus hampering and postponing the packet's normal timely delivery from source to destination."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [data-integrity](data-integrity.md)
- [datagram-integrity-service](datagram-integrity-service.md)
- [reference](reference.md)
- [data-integrity-service](data-integrity-service.md)
- [integrity](integrity.md)
- [sequence](sequence.md)
- [datagram](datagram.md)
- [individual](individual.md)
