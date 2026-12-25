---
term: trust-file PKI
slug: trust-file-pki
summary: A non-hierarchical PKI in which each certificate user has its own local file
  (which is used by application software) of trust anchors, i.e., either public keys
  or public-key certificates that the user trusts as starting points for certification
  paths.
summary_source: IETF RFC 4949
aliases: []
related_terms:
- public-key-infrastructure-pki
- public-key
- certification
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (I) A non-hierarchical PKI in which each certificate user has its own local file (which is used by application software) of trust anchors, i.e., either public keys or public-key certificates that the user trusts as starting points for certification paths. (See: trust anchor, web of trust. Compare: hierarchical PKI, mesh PKI.)
>
> Example: Popular browsers are distributed with an initial file of trust anchor certificates, which often are self-signed certificates. Users can add certificates to the file or delete from it. The file may be directly managed by the user, or the user's organization may manage it from a centralized server.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [public-key-infrastructure-pki](public-key-infrastructure-pki.md)
- [public-key](public-key.md)
- [certification](certification.md)
