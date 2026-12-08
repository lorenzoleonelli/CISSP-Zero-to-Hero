---
term: trust anchor CA
slug: trust-anchor-ca
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), a CA that is the subject
  of a trust anchor certificate or otherwise establishes a trust anchor key. (See:
  root, trusted CA.) Tutorial: The selection of a CA to be a trust anchor is a matter
  of policy. Some of the possible choices include (a) the top CA in a hierarchical
  PKI, (b) the CA that issued the verifier''s own certificate, or (c) any other CA
  in a network PKI. Different applications may rely on different trust anchors, or
  may accept paths that begin with any of a set of trust anchors. The IPS path validation
  algorithm is the same, regardless of the choice.'
aliases: []
related_terms:
- trusted-ca
- reference
- subject
- trust-anchor-certificate
- trust-anchor-key
- trust-anchor
- policy
- top-ca
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), a CA that is the subject of a trust anchor certificate or otherwise establishes a trust anchor key. (See: root, trusted CA.) Tutorial: The selection of a CA to be a trust anchor is a matter of policy. Some of the possible choices include (a) the top CA in a hierarchical PKI, (b) the CA that issued the verifier's own certificate, or (c) any other CA in a network PKI. Different applications may rely on different trust anchors, or may accept paths that begin with any of a set of trust anchors. The IPS path validation algorithm is the same, regardless of the choice.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A CA that is the subject of a trust anchor certificate or otherwise establishes a trust anchor key. (See: root, trusted CA.) Tutorial: The selection of a CA to be a trust anchor is a matter of policy. Some of the possible choices include (a) the top CA in a hierarchical PKI, (b) the CA that issued the verifier's own certificate, or (c) any other CA in a network PKI. Different applications may rely on different trust anchors, or may accept paths that begin with any of a set of trust anchors. The IPS path validation algorithm is the same, regardless of the choice."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [trusted-ca](trusted-ca.md)
- [reference](reference.md)
- [subject](subject.md)
- [trust-anchor-certificate](trust-anchor-certificate.md)
- [trust-anchor-key](trust-anchor-key.md)
- [trust-anchor](trust-anchor.md)
- [policy](policy.md)
- [top-ca](top-ca.md)
