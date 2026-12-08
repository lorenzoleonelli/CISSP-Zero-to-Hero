---
term: trust-file PKI
slug: trust-file-pki
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), a non-hierarchical
  PKI in which each certificate user has its own local file (which is used by application
  software) of trust anchors, i.e., either public keys or public-key certificates
  that the user trusts as starting points for certification paths. (See: trust anchor,
  web of trust. Compare: hierarchical PKI, mesh PKI.) Example: Popular browsers are
  distributed with an initial file of trust anchor certificates, which often are self-signed
  certificates. Users can add certificates to the file or delete from it. The file
  may be directly managed by the user, or the user''s organization may manage it from
  a centralized server.'
aliases: []
related_terms:
- trust-anchor
- web-of-trust
- hierarchical-pki
- mesh-pki
- reference
- certificate-user
- application
- software
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), a non-hierarchical PKI in which each certificate user has its own local file (which is used by application software) of trust anchors, i.e., either public keys or public-key certificates that the user trusts as starting points for certification paths. (See: trust anchor, web of trust. Compare: hierarchical PKI, mesh PKI.) Example: Popular browsers are distributed with an initial file of trust anchor certificates, which often are self-signed certificates. Users can add certificates to the file or delete from it. The file may be directly managed by the user, or the user's organization may manage it from a centralized server.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A non-hierarchical PKI in which each certificate user has its own local file (which is used by application software) of trust anchors, i.e., either public keys or public-key certificates that the user trusts as starting points for certification paths. (See: trust anchor, web of trust. Compare: hierarchical PKI, mesh PKI.) Example: Popular browsers are distributed with an initial file of trust anchor certificates, which often are self-signed certificates. Users can add certificates to the file or delete from it. The file may be directly managed by the user, or the user's organization may manage it from a centralized server."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [trust-anchor](trust-anchor.md)
- [web-of-trust](web-of-trust.md)
- [hierarchical-pki](hierarchical-pki.md)
- [mesh-pki](mesh-pki.md)
- [reference](reference.md)
- [certificate-user](certificate-user.md)
- [application](application.md)
- [software](software.md)
