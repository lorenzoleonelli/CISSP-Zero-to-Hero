---
term: revocation date
slug: revocation-date
manual_locked: false
summary: 'Per IETF RFC 4949 (Normative / Defined term), /X.509/ In a CRL entry, a
  date-time field that states when the certificate revocation occurred, i.e., when
  the CA declared the digital certificate to be invalid. (See: invalidity date.) Tutorial:
  The revocation date may not resolve some disputes because, in the worst case, all
  signatures made during the validity period of the certificate may have to be considered
  invalid. However, it may be desirable to treat a digital signature as valid even
  though the private key used to sign was compromised after the signing. If more is
  known about when the compromise actually occurred, a second date-time, an "invalidity
  date", can be included in an extension of the CRL entry.'
aliases: []
related_terms:
- invalidity-date
- x-509
- certificate-revocation
- digital-certificate
- validity-period
- certificate
- digital-signature
- private-key
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Normative / Defined term), /X.509/ In a CRL entry, a date-time field that states when the certificate revocation occurred, i.e., when the CA declared the digital certificate to be invalid. (See: invalidity date.) Tutorial: The revocation date may not resolve some disputes because, in the worst case, all signatures made during the validity period of the certificate may have to be considered invalid. However, it may be desirable to treat a digital signature as valid even though the private key used to sign was compromised after the signing. If more is known about when the compromise actually occurred, a second date-time, an "invalidity date", can be included in an extension of the CRL entry.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "/X.509/ In a CRL entry, a date-time field that states when the certificate revocation occurred, i.e., when the CA declared the digital certificate to be invalid. (See: invalidity date.) Tutorial: The revocation date may not resolve some disputes because, in the worst case, all signatures made during the validity period of the certificate may have to be considered invalid. However, it may be desirable to treat a digital signature as valid even though the private key used to sign was compromised after the signing. If more is known about when the compromise actually occurred, a second date-time, an "invalidity date", can be included in an extension of the CRL entry."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [invalidity-date](invalidity-date.md)
- [x-509](x-509.md)
- [certificate-revocation](certificate-revocation.md)
- [digital-certificate](digital-certificate.md)
- [validity-period](validity-period.md)
- [certificate](certificate.md)
- [digital-signature](digital-signature.md)
- [private-key](private-key.md)
