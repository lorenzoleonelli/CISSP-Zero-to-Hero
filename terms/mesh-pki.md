---
term: mesh PKI
slug: mesh-pki
summary: A non-hierarchical PKI architecture in which there are several trusted CAs
  rather than a single root. Each certificate user bases path validations on the public
  key of one of the trusted CAs, usually the one that issued that user's own public-key
  certificate.
summary_source: IETF RFC 4949
aliases: []
related_terms:
- public-key-infrastructure-pki
- public-key
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (I) A non-hierarchical PKI architecture in which there are several trusted CAs rather than a single root. Each certificate user bases path validations on the public key of one of the trusted CAs, usually the one that issued that user's own public-key certificate. Rather than having superior-to-subordinate relationships between CAs, the relationships are peer-to-peer, and CAs issue cross-certificates to each other. (Compare: hierarchical PKI, trust-file PKI.)
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [public-key-infrastructure-pki](public-key-infrastructure-pki.md)
- [public-key](public-key.md)
