---
term: invalidity date
slug: invalidity-date
summary: An X.509 CRL entry extension that "indicates the date at which it is known
  or suspected that the [revoked certificate's private key] was compromised or that
  the certificate should otherwise be considered invalid." [X509].
summary_source: IETF RFC 4949
aliases: []
related_terms:
- certificate-revocation-list-crl
- private-key
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (N) An X.509 CRL entry extension that "indicates the date at which it is known or suspected that the [revoked certificate's private key] was compromised or that the certificate should otherwise be considered invalid." [X509].
>
> Tutorial: This date may be earlier than the revocation date in the CRL entry, and may even be earlier than the date of issue of earlier CRLs. However, the invalidity date is not, by itself,
>
> sufficient for purposes of non-repudiation service. For example, to fraudulently repudiate a validly generated signature, a private key holder may falsely claim that the key was compromised at some time in the past.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [certificate-revocation-list-crl](certificate-revocation-list-crl.md)
- [private-key](private-key.md)
