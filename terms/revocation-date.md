---
term: revocation date
slug: revocation-date
summary: In a CRL entry, a date-time field that states when the certificate revocation
  occurred, i.e., when the CA declared the digital certificate to be invalid.
summary_source: IETF RFC 4949
aliases: []
related_terms:
- certificate-revocation-list-crl
- certificate-revocation
- certificate-authority-ca
- digital-certificate
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (N) /X.509/ In a CRL entry, a date-time field that states when the certificate revocation occurred, i.e., when the CA declared the digital certificate to be invalid. (See: invalidity date.)
>
> Tutorial: The revocation date may not resolve some disputes because, in the worst case, all signatures made during the validity period of the certificate may have to be considered invalid. However, it may be desirable to treat a digital signature
>
> as valid even though the private key used to sign was compromised after the signing. If more is known about when the compromise actually occurred, a second date-time, an "invalidity date", can be included in an extension of the CRL entry.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [certificate-revocation-list-crl](certificate-revocation-list-crl.md)
- [certificate-revocation](certificate-revocation.md)
- [certificate-authority-ca](certificate-authority-ca.md)
- [digital-certificate](digital-certificate.md)
