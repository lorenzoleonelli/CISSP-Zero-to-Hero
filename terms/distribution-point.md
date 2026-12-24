---
term: distribution point
slug: distribution-point
manual_locked: false
summary: An X.500 Directory entry or other information source that is named in a v3
  X.509 public-key certificate extension as a location from which to obtain a CRL
  that may list the certificate.
summary_source: IETF RFC 4949 (Informational / Cross-reference)
aliases: []
related_terms:
- certificate-profile
- x-509-public-key-certificate
- extension
- certificate
- certificate-revocation-list-crl
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> An X.500 Directory entry or other information source that is named in a v3 X.509 public-key certificate extension as a location from which to obtain a CRL that may list the certificate.
>
> Tutorial: A v3 X.509 public-key certificate may have a "cRLDistributionPoints" extension that names places to get CRLs on which the certificate might be listed. (See: certificate profile.) A CRL obtained from a distribution point may (a) cover either all reasons for which a certificate might be revoked or only some of the reasons, (b) be issued by either the authority that signed the certificate or some other authority, and (c) contain revocation entries for only a subset of the full set of certificates issued by one CA or (d) contain revocation entries for multiple CAs.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [certificate-profile](certificate-profile.md)
- [x-509-public-key-certificate](x-509-public-key-certificate.md)
- [extension](extension.md)
- [certificate](certificate.md)
- [certificate-revocation-list-crl](certificate-revocation-list-crl.md)
