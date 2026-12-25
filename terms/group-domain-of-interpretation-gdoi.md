---
term: Group Domain of Interpretation (GDOI)
slug: group-domain-of-interpretation-gdoi
summary: 'An ISAKMP/IKE domain of interpretation for group key management; i.e., a
  phase 2 protocol in ISAKMP. [R3547] Tutorial: In this group key management model
  that extends the ISAKMP standard, the protocol is run between a group member and
  a "group controller/key server", which establishes security associations [R4301]…'
summary_source: IETF RFC 4949
aliases:
- GDOI
related_terms:
- key-management
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (I) An ISAKMP/IKE domain of interpretation for group key management; i.e., a phase 2 protocol in ISAKMP. [R3547] (See: secure multicast.)
>
> Tutorial: In this group key management model that extends the ISAKMP standard, the protocol is run between a group member and a "group controller/key server", which establishes security associations [R4301] among authorized group members. The GDOI protocol is itself protected by an ISAKMP phase 1 association.
>
> For example, multicast applications may use ESP to protect their data traffic. GDOI carries the needed security association parameters for ESP. In this way, GDOI supports multicast ESP with group authentication of ESP packets using a shared, group key.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [key-management](key-management.md)
