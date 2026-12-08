---
term: invalidity date
slug: invalidity-date
manual_locked: false
summary: 'Per IETF RFC 4949 (Normative / Defined term), an X.509 CRL entry extension
  that "indicates the date at which it is known or suspected that the [revoked certificate''s
  private key] was compromised or that the certificate should otherwise be considered
  invalid." [X509]. Tutorial: This date may be earlier than the revocation date in
  the CRL entry, and may even be earlier than the date of issue of earlier CRLs. However,
  the invalidity date is not, by itself, sufficient for purposes of non-repudiation
  service. For example, to fraudulently repudiate a validly generated signature, a
  private key holder may falsely claim that the key was compromised at some time in
  the past.'
aliases: []
related_terms:
- x-509
- extension
- certificate
- private-key
- metadata-compromised
- revocation-date
- issue
- non-repudiation-service
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Normative / Defined term), an X.509 CRL entry extension that "indicates the date at which it is known or suspected that the [revoked certificate's private key] was compromised or that the certificate should otherwise be considered invalid." [X509]. Tutorial: This date may be earlier than the revocation date in the CRL entry, and may even be earlier than the date of issue of earlier CRLs. However, the invalidity date is not, by itself, sufficient for purposes of non-repudiation service. For example, to fraudulently repudiate a validly generated signature, a private key holder may falsely claim that the key was compromised at some time in the past.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "An X.509 CRL entry extension that "indicates the date at which it is known or suspected that the [revoked certificate's private key] was compromised or that the certificate should otherwise be considered invalid." [X509]. Tutorial: This date may be earlier than the revocation date in the CRL entry, and may even be earlier than the date of issue of earlier CRLs. However, the invalidity date is not, by itself, sufficient for purposes of non-repudiation service. For example, to fraudulently repudiate a validly generated signature, a private key holder may falsely claim that the key was compromised at some time in the past."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [x-509](x-509.md)
- [extension](extension.md)
- [certificate](certificate.md)
- [private-key](private-key.md)
- [metadata-compromised](metadata-compromised.md)
- [revocation-date](revocation-date.md)
- [issue](issue.md)
- [non-repudiation-service](non-repudiation-service.md)
