---
term: Self-signed certificate
slug: self-signed-certificate
manual_locked: false
summary: 'Per NIST CSRC (NIST SP 800-57 Part 1 Rev. 4), a public-key certificate whose
  digital signature may be verified by the public key contained within the certificate.
  The signature on a self-signed certificate protects the integrity of the data, but
  does not guarantee the authenticity of the information. The trust of self-signed
  certificates is based on the secure procedures used to distribute them. Per IETF
  RFC 4949 (Informational / Cross-reference), a public-key certificate for which the
  public key bound by the certificate and the private key used to sign the certificate
  are components of the same key pair, which belongs to the signer. (Compare: root
  certificate.) Tutorial: In a self-signed X.509 public-key certificate, the issuer''s
  DN is the same as the subject''s DN.'
aliases: []
related_terms:
- root-certificate
- public
- certificate
- digital-signature
- public-key
- signature
- integrity
- authenticity
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/self_signed_certificate
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 5)
  url: https://csrc.nist.gov/glossary/term/self_signed_certificate
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 3)
  url: https://csrc.nist.gov/glossary/term/self_signed_certificate
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (NIST SP 800-57 Part 1 Rev. 4), a public-key certificate whose digital signature may be verified by the public key contained within the certificate. The signature on a self-signed certificate protects the integrity of the data, but does not guarantee the authenticity of the information. The trust of self-signed certificates is based on the secure procedures used to distribute them. Per IETF RFC 4949 (Informational / Cross-reference), a public-key certificate for which the public key bound by the certificate and the private key used to sign the certificate are components of the same key pair, which belongs to the signer. (Compare: root certificate.) Tutorial: In a self-signed X.509 public-key certificate, the issuer's DN is the same as the subject's DN.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
> "A public-key certificate whose digital signature may be verified by the public key contained within the certificate. The signature on a self-signed certificate protects the integrity of the data, but does not guarantee the authenticity of the information. The trust of self-signed certificates is based on the secure procedures used to distribute them."
> Link: https://csrc.nist.gov/glossary/term/self_signed_certificate

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 5)
> "A public-key certificate whose digital signature may be verified by the public key contained within the certificate. The signature on a self-signed certificate protects the integrity of the information within the certificate but does not guarantee the authenticity of that information. The trust of self-signed certificates is based on the secure procedures used to distribute them."
> Link: https://csrc.nist.gov/glossary/term/self_signed_certificate

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 3)
> "A public-key certificate whose digital signature may be verified by the public key contained within the certificate. The signature on a self- signed certificate protects the integrity of the data, but does not guarantee the authenticity of the information. The trust of self-signed certificates is based on the secure procedures used to distribute them."
> Link: https://csrc.nist.gov/glossary/term/self_signed_certificate

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A public-key certificate for which the public key bound by the certificate and the private key used to sign the certificate are components of the same key pair, which belongs to the signer. (Compare: root certificate.) Tutorial: In a self-signed X.509 public-key certificate, the issuer's DN is the same as the subject's DN."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [root-certificate](root-certificate.md)
- [public](public.md)
- [certificate](certificate.md)
- [digital-signature](digital-signature.md)
- [public-key](public-key.md)
- [signature](signature.md)
- [integrity](integrity.md)
- [authenticity](authenticity.md)
