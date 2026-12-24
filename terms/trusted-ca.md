---
term: trusted CA
slug: trusted-ca
manual_locked: false
summary: 'A CA upon which a certificate user relies as issuing valid certificates;
  especially a CA that is used as a trust anchor CA. (See: certification path, root,
  trust anchor CA, validation.) Tutorial.'
summary_source: IETF RFC 4949 (Informational / Cross-reference)
aliases: []
related_terms:
- root
- validation
- certification-path
- trust-anchor-ca
- path-validation
- certificate-user
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> A CA upon which a certificate user relies as issuing valid certificates; especially a CA that is used as a trust anchor CA. (See: certification path, root, trust anchor CA, validation.)
>
> Tutorial. This trust is transitive to the extent that the X.509 certificate extensions permit; that is, if a trusted CA issues a certificate to another CA, a user that trusts the first CA also trusts the second CA if the user succeeds in validating the certificate path (see: path validation).
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [root](root.md)
- [validation](validation.md)
- [certification-path](certification-path.md)
- [trust-anchor-ca](trust-anchor-ca.md)
- [path-validation](path-validation.md)
- [certificate-user](certificate-user.md)
