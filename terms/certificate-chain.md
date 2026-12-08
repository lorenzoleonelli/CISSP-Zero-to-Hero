---
term: Certificate Chain
slug: certificate-chain
manual_locked: false
summary: 'Per NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16C, NIST SP 1800-16D), an
  ordered list of certificates that starts with an end-entity certificate, includes
  one or more certificate authority (CA) certificates, and ends with the end-entity
  certificate’s root CA certificate, where each certificate in the chain is the certificate
  of the CA that issued the previous certificate. By checking to see if each certificate
  in the chain was issued by a trusted CA, the receiver of an end-user certificate
  can determine whether or not it should trust the end-entity certificate by verifying
  the signatures in the chain of certificates. Per IETF RFC 4949 (Deprecated usage),
  synonym for "certification path". (See: trust chain.) Deprecated Term: IDOCs SHOULD
  NOT use this term; it duplicates the meaning of a standardized term. Instead, use
  "certification path".'
aliases: []
related_terms:
- trust-chain
- entity
- certificate
- certificate-authority-ca
- ca-certificate
- chain
- trusted-ca
- receiver
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16C, NIST SP 1800-16D)
  url: https://csrc.nist.gov/glossary/term/certificate_chain
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Deprecated usage)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16C, NIST SP 1800-16D), an ordered list of certificates that starts with an end-entity certificate, includes one or more certificate authority (CA) certificates, and ends with the end-entity certificate’s root CA certificate, where each certificate in the chain is the certificate of the CA that issued the previous certificate. By checking to see if each certificate in the chain was issued by a trusted CA, the receiver of an end-user certificate can determine whether or not it should trust the end-entity certificate by verifying the signatures in the chain of certificates. Per IETF RFC 4949 (Deprecated usage), synonym for "certification path". (See: trust chain.) Deprecated Term: IDOCs SHOULD NOT use this term; it duplicates the meaning of a standardized term. Instead, use "certification path".

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16C, NIST SP 1800-16D)
> "An ordered list of certificates that starts with an end-entity certificate, includes one or more certificate authority (CA) certificates, and ends with the end-entity certificate’s root CA certificate, where each certificate in the chain is the certificate of the CA that issued the previous certificate. By checking to see if each certificate in the chain was issued by a trusted CA, the receiver of an end-user certificate can determine whether or not it should trust the end-entity certificate by verifying the signatures in the chain of certificates."
> Link: https://csrc.nist.gov/glossary/term/certificate_chain

### IETF RFC 4949 — IETF RFC 4949 (Deprecated usage)
> "Synonym for "certification path". (See: trust chain.) Deprecated Term: IDOCs SHOULD NOT use this term; it duplicates the meaning of a standardized term. Instead, use "certification path"."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [trust-chain](trust-chain.md)
- [entity](entity.md)
- [certificate](certificate.md)
- [certificate-authority-ca](certificate-authority-ca.md)
- [ca-certificate](ca-certificate.md)
- [chain](chain.md)
- [trusted-ca](trusted-ca.md)
- [receiver](receiver.md)
