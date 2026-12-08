---
term: trusted CA
slug: trusted-ca
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), a CA upon which a certificate
  user relies as issuing valid certificates; especially a CA that is used as a trust
  anchor CA. (See: certification path, root, trust anchor CA, validation.) Tutorial.
  This trust is transitive to the extent that the X.509 certificate extensions permit;
  that is, if a trusted CA issues a certificate to another CA, a user that trusts
  the first CA also trusts the second CA if the user succeeds in validating the certificate
  path (see: path validation).'
aliases: []
related_terms:
- certification-path
- trust-anchor-ca
- validation
- path-validation
- reference
- certificate-user
- trust
- x-509-certificate
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), a CA upon which a certificate user relies as issuing valid certificates; especially a CA that is used as a trust anchor CA. (See: certification path, root, trust anchor CA, validation.) Tutorial. This trust is transitive to the extent that the X.509 certificate extensions permit; that is, if a trusted CA issues a certificate to another CA, a user that trusts the first CA also trusts the second CA if the user succeeds in validating the certificate path (see: path validation).

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A CA upon which a certificate user relies as issuing valid certificates; especially a CA that is used as a trust anchor CA. (See: certification path, root, trust anchor CA, validation.) Tutorial. This trust is transitive to the extent that the X.509 certificate extensions permit; that is, if a trusted CA issues a certificate to another CA, a user that trusts the first CA also trusts the second CA if the user succeeds in validating the certificate path (see: path validation)."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [certification-path](certification-path.md)
- [trust-anchor-ca](trust-anchor-ca.md)
- [validation](validation.md)
- [path-validation](path-validation.md)
- [reference](reference.md)
- [certificate-user](certificate-user.md)
- [trust](trust.md)
- [x-509-certificate](x-509-certificate.md)
