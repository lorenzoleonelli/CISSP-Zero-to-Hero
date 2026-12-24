---
term: mesh PKI
slug: mesh-pki
manual_locked: false
summary: A non-hierarchical PKI architecture in which there are several trusted CAs
  rather than a single root. Each certificate user bases path validations on the public
  key of one of the trusted CAs, usually the one that issued that user's own public-key
  certificate.
summary_source: IETF RFC 4949 (Informational / Cross-reference)
aliases: []
related_terms:
- hierarchical-pki
- trust-file-pki
- architecture
- trusted
- certificate-user
- public-key
- certificate
- public-key-infrastructure-pki
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A non-hierarchical PKI architecture in which there are several trusted CAs rather than a single root. Each certificate user bases path validations on the public key of one of the trusted CAs, usually the one that issued that user's own public-key certificate. Rather than having superior-to-subordinate relationships between CAs, the relationships are peer-to-peer, and CAs issue cross-certificates to each other. (Compare: hierarchical PKI, trust-file PKI.)"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [hierarchical-pki](hierarchical-pki.md)
- [trust-file-pki](trust-file-pki.md)
- [architecture](architecture.md)
- [trusted](trusted.md)
- [certificate-user](certificate-user.md)
- [public-key](public-key.md)
- [certificate](certificate.md)
- [public-key-infrastructure-pki](public-key-infrastructure-pki.md)
