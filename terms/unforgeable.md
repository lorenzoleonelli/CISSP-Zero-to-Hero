---
term: unforgeable
slug: unforgeable
summary: The property of a cryptographic data structure (i.e., a data structure that
  is defined using one or more cryptographic functions, e.g., "digital certificate")
  that makes it computationally infeasible to construct (i.e., compute) an unauthorized
  but correct value of the structure without having knowledge of one of more…
summary_source: IETF RFC 4949
aliases: []
related_terms:
- digital-certificate
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (I) /cryptography/ The property of a cryptographic data structure (i.e., a data structure that is defined using one or more cryptographic functions, e.g., "digital certificate") that makes it computationally infeasible to construct (i.e., compute) an unauthorized but correct value of the structure without having knowledge of one of more keys.
>
> Tutorial: This definition is narrower than general English usage, where "unforgeable" means unable to be fraudulently created or duplicated. In that broader sense, anyone can forge a digital certificate containing any set of data items whatsoever by generating the to-be-signed certificate and signing it with any private key whatsoever. But for PKI purposes, the forged data structure is invalid if it is not signed with the true private key of the claimed issuer; thus, the forgery will be detected when a certificate user uses the true public key of the claimed issuer to verify the signature.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [digital-certificate](digital-certificate.md)
