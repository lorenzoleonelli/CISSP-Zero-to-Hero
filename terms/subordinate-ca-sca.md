---
term: subordinate CA
slug: subordinate-ca-sca
summary: A CA whose public-key certificate is issued by another (superior) CA.
summary_source: IETF RFC 4949
aliases:
- SCA
related_terms:
- certificate-authority-ca
- public-key
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> 1. (I) A CA whose public-key certificate is issued by another (superior) CA. (See: certification hierarchy. Compare: cross- certification.)
>
> 2. (O) /MISSI/ The fourth-highest (i.e., bottom) level of a MISSI certification hierarchy; a MISSI CA whose public-key certificate is signed by a MISSI CA rather than by a MISSI PCA. A MISSI SCA is the administrative authority for a subunit of an organization, established when it is desirable to organizationally distribute or decentralize the CA service. The term refers both to that authoritative office or role, and to the person who fills that office. A MISSI SCA registers end users and issues their certificates and may also register ORAs, but may not register other CAs. An SCA periodically issues a CRL.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [certificate-authority-ca](certificate-authority-ca.md)
- [public-key](public-key.md)
