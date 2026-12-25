---
term: trust anchor CA
slug: trust-anchor-ca
summary: 'A CA that is the subject of a trust anchor certificate or otherwise establishes
  a trust anchor key. Tutorial: The selection of a CA to be a trust anchor is a matter
  of policy.'
summary_source: IETF RFC 4949
aliases: []
related_terms:
- certificate-authority-ca
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (I) A CA that is the subject of a trust anchor certificate or otherwise establishes a trust anchor key. (See: root, trusted CA.)
>
> Tutorial: The selection of a CA to be a trust anchor is a matter of policy. Some of the possible choices include (a) the top CA in a hierarchical PKI, (b) the CA that issued the verifier's own certificate, or (c) any other CA in a network PKI. Different applications may rely on different trust anchors, or may accept paths that begin with any of a set of trust anchors. The IPS path validation algorithm is the same, regardless of the choice.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [certificate-authority-ca](certificate-authority-ca.md)
