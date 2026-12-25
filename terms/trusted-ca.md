---
term: trusted CA
slug: trusted-ca
summary: A CA upon which a certificate user relies as issuing valid certificates;
  especially a CA that is used as a trust anchor CA. Tutorial.
summary_source: IETF RFC 4949
aliases: []
related_terms:
- certificate-authority-ca
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (I) A CA upon which a certificate user relies as issuing valid certificates; especially a CA that is used as a trust anchor CA. (See: certification path, root, trust anchor CA, validation.)
>
> Tutorial. This trust is transitive to the extent that the X.509 certificate extensions permit; that is, if a trusted CA issues a certificate to another CA, a user that trusts the first CA also trusts the second CA if the user succeeds in validating the certificate path (see: path validation).
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [certificate-authority-ca](certificate-authority-ca.md)
