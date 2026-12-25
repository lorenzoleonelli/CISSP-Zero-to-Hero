---
term: end entity (EE)
slug: end-entity
summary: A system entity that is the subject of a public-key certificate and that
  is using, or is permitted and able to use, the matching private key only for purposes
  other than signing a digital certificate; i.e., an entity that is not a CA.
summary_source: IETF RFC 4949
aliases:
- EE
related_terms:
- public-key
- private-key
- digital-certificate
- certificate-authority-ca
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> 1. (I) A system entity that is the subject of a public-key certificate and that is using, or is permitted and able to use, the matching private key only for purposes other than signing a digital certificate; i.e., an entity that is not a CA.
>
> 2. (O) "A certificate subject [that] uses its public [sic] key for purposes other than signing certificates." [X509]
>
> Deprecated Definition: IDOCs SHOULD NOT use definition 2, which is misleading and incomplete. First, that definition should have said "private key" rather than "public key" because certificates are not usefully signed with a public key. Second, the X.509 definition is ambiguous regarding whether an end entity may or may not use the private key to sign a certificate, i.e., whether the subject may be a CA. The intent of X.509's authors was that an end entity certificate is not valid for use in verifying a signature
>
> on an X.509 certificate or X.509 CRL. Thus, it would have been better for the X.509 definition to have said "only for purposes other than signing certificates".
>
> Usage: Despite the problems in the X.509 definition, the term itself is useful in describing applications of asymmetric cryptography. The way the term is used in X.509 implies that it was meant to be defined, as we have done here, relative to roles that an entity (which is associated with an OSI end system) is playing or is permitted to play in applications of asymmetric cryptography other than the PKI that supports applications.
>
> Tutorial: Whether a subject can play both CA and non-CA roles, with either the same or different certificates, is a matter of policy. (See: CPS.) A v3 X.509 public-key certificate may have a "basicConstraints" extension containing a "cA" value that specifically "indicates whether or not the public key may be used to verify certificate signatures". (See: certificate profile.)
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### IETF RFC 4949 — IETF RFC 4949
> (D) Abbreviation of "end entity" and other terms.
>
> Deprecated Abbreviation: IDOCs SHOULD NOT use this abbreviation; there could be confusion among "end entity", "end-to-end encryption", "escrowed encryption standard", and other terms.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [public-key](public-key.md)
- [private-key](private-key.md)
- [digital-certificate](digital-certificate.md)
- [certificate-authority-ca](certificate-authority-ca.md)
