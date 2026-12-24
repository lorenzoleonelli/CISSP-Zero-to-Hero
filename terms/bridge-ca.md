---
term: bridge CA
slug: bridge-ca
manual_locked: false
summary: 'A PKI consisting of only a CA that cross-certifies with CAs of some other
  PKIs. (See: cross-certification. Compare: bridge.) Tutorial: A bridge CA functions
  as a hub that enables a certificate user in any of the PKIs that attach to the bridge,
  to validate certificates issued in the other attached PKIs.'
summary_source: IETF RFC 4949 (Informational / Cross-reference)
aliases: []
related_terms:
- cross-certification
- bridge
- certificate-user
- validate
- public-key-infrastructure-pki
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> A PKI consisting of only a CA that cross-certifies with CAs of some other PKIs. (See: cross-certification. Compare: bridge.)
>
> Tutorial: A bridge CA functions as a hub that enables a certificate user in any of the PKIs that attach to the bridge, to validate certificates issued in the other attached PKIs.
>
> ```text
> For example, a bridge CA (BCA)                 CA1
> could cross-certify with four                   ^
> PKIs that have the roots CA1,                   |
> CA2, CA3, and CA4. The cross-                   v
> certificates that the roots            CA2 <-> BCA <-> CA3
> exchange with the BCA enable an                 ^
> end entity EE1 certified under                  |
> under CA1 in PK1 to construct                   v
> a certification path needed to                 CA4
> validate the certificate of
> end entity EE2 under CA2,           CA1 -> BCA -> CA2 -> EE2
> or vice versa.                     CA2 -> BCA -> CA1 -> EE1
> ```
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [cross-certification](cross-certification.md)
- [bridge](bridge.md)
- [certificate-user](certificate-user.md)
- [validate](validate.md)
- [public-key-infrastructure-pki](public-key-infrastructure-pki.md)
