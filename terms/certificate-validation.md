---
term: certificate validation
slug: certificate-validation
manual_locked: false
summary: 'Per IETF RFC 4949, 1. (I) An act or process by which a certificate user
  establishes that the assertions made by a digital certificate can be trusted. (See:
  valid certificate, validate vs. verify.) 2. (O) "The process of ensuring that a
  certificate was valid at a given time, including possibly the construction and processing
  of a certification path [R4158], and ensuring that all certificates in that path
  were valid (i.e. were not expired or revoked) at that given time." [X509] Tutorial:
  To validate a certificate, a certificate user checks that the certificate is properly
  formed and signed and is currently in force: - Checks the syntax and semantics:
  Parses the certificate''s syntax and interprets its semantics, applying rules specified
  for and by its data fields, such as for critical extensions in an X.509 certificate.
  - Checks the signature: Uses the issuer''s public key to verify the digital signature
  of the CA who issued the certificate in question. If the verifier obtains the issuer''s
  public key from the issuer''s own public-key certificate, that certificate should
  be validated, too. That validation may lead to yet another certificate to be validated,
  and so on. Thus, in general, certificate validation involves discovering and validating
  a certification path. - Checks currency and revocation: Verifies that the certificate
  is currently in force by checking that the current date and time are within the
  validity period (if that is specified in the certificate) and that the certificate
  is not listed on a CRL or otherwise announced as invalid. (The CRLs also must be
  checked by a similar validation process.).'
aliases: []
related_terms:
- valid-certificate
- process
- certificate-user
- digital-certificate
- trusted
- validate-vs-verify
- certificate
- processing
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949, 1. (I) An act or process by which a certificate user establishes that the assertions made by a digital certificate can be trusted. (See: valid certificate, validate vs. verify.) 2. (O) "The process of ensuring that a certificate was valid at a given time, including possibly the construction and processing of a certification path [R4158], and ensuring that all certificates in that path were valid (i.e. were not expired or revoked) at that given time." [X509] Tutorial: To validate a certificate, a certificate user checks that the certificate is properly formed and signed and is currently in force: - Checks the syntax and semantics: Parses the certificate's syntax and interprets its semantics, applying rules specified for and by its data fields, such as for critical extensions in an X.509 certificate. - Checks the signature: Uses the issuer's public key to verify the digital signature of the CA who issued the certificate in question. If the verifier obtains the issuer's public key from the issuer's own public-key certificate, that certificate should be validated, too. That validation may lead to yet another certificate to be validated, and so on. Thus, in general, certificate validation involves discovering and validating a certification path. - Checks currency and revocation: Verifies that the certificate is currently in force by checking that the current date and time are within the validity period (if that is specified in the certificate) and that the certificate is not listed on a CRL or otherwise announced as invalid. (The CRLs also must be checked by a similar validation process.).

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949
> "1. (I) An act or process by which a certificate user establishes that the assertions made by a digital certificate can be trusted. (See: valid certificate, validate vs. verify.) 2. (O) "The process of ensuring that a certificate was valid at a given time, including possibly the construction and processing of a certification path [R4158], and ensuring that all certificates in that path were valid (i.e. were not expired or revoked) at that given time." [X509] Tutorial: To validate a certificate, a certificate user checks that the certificate is properly formed and signed and is currently in force: - Checks the syntax and semantics: Parses the certificate's syntax and interprets its semantics, applying rules specified for and by its data fields, such as for critical extensions in an X.509 certificate. - Checks the signature: Uses the issuer's public key to verify the digital signature of the CA who issued the certificate in question. If the verifier obtains the issuer's public key from the issuer's own public-key certificate, that certificate should be validated, too. That validation may lead to yet another certificate to be validated, and so on. Thus, in general, certificate validation involves discovering and validating a certification path. - Checks currency and revocation: Verifies that the certificate is currently in force by checking that the current date and time are within the validity period (if that is specified in the certificate) and that the certificate is not listed on a CRL or otherwise announced as invalid. (The CRLs also must be checked by a similar validation process.)"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [valid-certificate](valid-certificate.md)
- [process](process.md)
- [certificate-user](certificate-user.md)
- [digital-certificate](digital-certificate.md)
- [trusted](trusted.md)
- [validate-vs-verify](validate-vs-verify.md)
- [certificate](certificate.md)
- [processing](processing.md)
