---
term: Path Validation
slug: path-validation
manual_locked: false
summary: The process of verifying the binding between the subject identifier and subject
  public key in a certificate, based on the public key of a trust anchor, through
  the validation of a chain of certificates that begins with a certificate issued
  by the trust anchor and ends with the target certificate.
summary_source: NIST CSRC (FIPS 201-3)
aliases: []
related_terms:
- certificate-validation
- subject
- identifier
- public-key
- certificate
- ta
- validation
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (FIPS 201-3)
  url: https://csrc.nist.gov/glossary/term/path_validation
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### NIST CSRC — NIST CSRC (FIPS 201-3)
> "The process of verifying the binding between the subject identifier and subject public key in a certificate, based on the public key of a trust anchor, through the validation of a chain of certificates that begins with a certificate issued by the trust anchor and ends with the target certificate. Successful path validation provides strong evidence that the information in the target certificate is trustworthy."
> Link: https://csrc.nist.gov/glossary/term/path_validation

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> The process of validating (a) all of the digital certificates in a certification path and (b) the required relationships between those certificates, thus validating the contents of the last certificate on the path. (See: certificate validation.)
>
> Tutorial: To promote interoperable PKI applications in the Internet, RFC 3280 specifies a detailed algorithm for validation of a certification path.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [certificate-validation](certificate-validation.md)
- [subject](subject.md)
- [identifier](identifier.md)
- [public-key](public-key.md)
- [certificate](certificate.md)
- [ta](ta.md)
- [validation](validation.md)
