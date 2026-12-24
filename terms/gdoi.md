---
term: GDOI
slug: gdoi
manual_locked: false
summary: 'An ISAKMP/IKE domain of interpretation for group key management; i.e., a
  phase 2 protocol in ISAKMP. [R3547] (See: secure multicast.) Tutorial: In this group
  key management model that extends the ISAKMP standard, the protocol is run between
  a group member and a "group controller/key server", which establishes security…'
summary_source: IETF RFC 4949 (Informational / Cross-reference)
aliases:
- Group Domain of Interpretation (GDOI)
- Group Domain of Interpretation
related_terms:
- secure-multicast
- doi
- key-management
- server
- internet-security-association-and-key-management-protocol-isakmp
- internet-key-exchange-ike
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Other / Non-security term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949 (Other / Non-security term)
> "See: Group Domain of Interpretation."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> An ISAKMP/IKE domain of interpretation for group key management; i.e., a phase 2 protocol in ISAKMP. [R3547] (See: secure multicast.)
>
> Tutorial: In this group key management model that extends the ISAKMP standard, the protocol is run between a group member and a "group controller/key server", which establishes security associations [R4301] among authorized group members. The GDOI protocol is itself protected by an ISAKMP phase 1 association.
>
> For example, multicast applications may use ESP to protect their data traffic. GDOI carries the needed security association parameters for ESP. In this way, GDOI supports multicast ESP with group authentication of ESP packets using a shared, group key.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [secure-multicast](secure-multicast.md)
- [doi](doi.md)
- [key-management](key-management.md)
- [server](server.md)
- [internet-security-association-and-key-management-protocol-isakmp](internet-security-association-and-key-management-protocol-isakmp.md)
- [internet-key-exchange-ike](internet-key-exchange-ike.md)
