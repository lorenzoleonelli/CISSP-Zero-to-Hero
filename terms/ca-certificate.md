---
term: CA certificate
slug: ca-certificate
manual_locked: false
summary: 'Per IETF RFC 4949 (Deprecated usage), "A [digital] certificate for one CA
  issued by another CA." [X509] Deprecated Definition: IDOCs SHOULD NOT use the term
  with this definition; the definition is ambiguous with regard to how the certificate
  is constructed and how it is intended to be used. IDOCs that use this term SHOULD
  provide a technical definition for it. (See: certificate profile.) Tutorial: There
  is no single, obvious choice for a technical definition of this term. Different
  PKIs can use different certificate profiles, and X.509 provides several choices
  of how to issue certificates to CAs. For example, one possible definition is the
  following: A v3 X.509 public-key certificate that has a "basicConstraints" extension
  containing a "cA" value of "TRUE". That would specifically indicate that "the certified
  public key may be used to verify certificate signatures", i.e., that the private
  key may be used by a CA. However, there also are other ways to indicate such usage.
  The certificate may have a "key Usage" extension that indicates the purposes for
  which the public key may be used, and one of the values that X.509 defines for that
  extension is "keyCertSign", to indicate that the certificate may be used for verifying
  a CA''s signature on certificates. If "keyCertSign" is present in a certificate
  that also has a "basicConstraints" extension, then "cA" is set to "TRUE" in that
  extension. Alternatively, a CA could be issued a certificate in which "keyCertSign"
  is asserted without "basicConstraints" being present; and an entity that acts as
  a CA could be issued a certificate with "keyUsage" set to other values, either with
  or without "keyCertSign".'
aliases: []
related_terms:
- certificate-profile
- deprecated
- certificate
- x-509
- issue
- x-509-public-key-certificate
- extension
- value
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Deprecated usage)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Deprecated usage), "A [digital] certificate for one CA issued by another CA." [X509] Deprecated Definition: IDOCs SHOULD NOT use the term with this definition; the definition is ambiguous with regard to how the certificate is constructed and how it is intended to be used. IDOCs that use this term SHOULD provide a technical definition for it. (See: certificate profile.) Tutorial: There is no single, obvious choice for a technical definition of this term. Different PKIs can use different certificate profiles, and X.509 provides several choices of how to issue certificates to CAs. For example, one possible definition is the following: A v3 X.509 public-key certificate that has a "basicConstraints" extension containing a "cA" value of "TRUE". That would specifically indicate that "the certified public key may be used to verify certificate signatures", i.e., that the private key may be used by a CA. However, there also are other ways to indicate such usage. The certificate may have a "key Usage" extension that indicates the purposes for which the public key may be used, and one of the values that X.509 defines for that extension is "keyCertSign", to indicate that the certificate may be used for verifying a CA's signature on certificates. If "keyCertSign" is present in a certificate that also has a "basicConstraints" extension, then "cA" is set to "TRUE" in that extension. Alternatively, a CA could be issued a certificate in which "keyCertSign" is asserted without "basicConstraints" being present; and an entity that acts as a CA could be issued a certificate with "keyUsage" set to other values, either with or without "keyCertSign".

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Deprecated usage)
> ""A [digital] certificate for one CA issued by another CA." [X509] Deprecated Definition: IDOCs SHOULD NOT use the term with this definition; the definition is ambiguous with regard to how the certificate is constructed and how it is intended to be used. IDOCs that use this term SHOULD provide a technical definition for it. (See: certificate profile.) Tutorial: There is no single, obvious choice for a technical definition of this term. Different PKIs can use different certificate profiles, and X.509 provides several choices of how to issue certificates to CAs. For example, one possible definition is the following: A v3 X.509 public-key certificate that has a "basicConstraints" extension containing a "cA" value of "TRUE". That would specifically indicate that "the certified public key may be used to verify certificate signatures", i.e., that the private key may be used by a CA. However, there also are other ways to indicate such usage. The certificate may have a "key Usage" extension that indicates the purposes for which the public key may be used, and one of the values that X.509 defines for that extension is "keyCertSign", to indicate that the certificate may be used for verifying a CA's signature on certificates. If "keyCertSign" is present in a certificate that also has a "basicConstraints" extension, then "cA" is set to "TRUE" in that extension. Alternatively, a CA could be issued a certificate in which "keyCertSign" is asserted without "basicConstraints" being present; and an entity that acts as a CA could be issued a certificate with "keyUsage" set to other values, either with or without "keyCertSign"."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [certificate-profile](certificate-profile.md)
- [deprecated](deprecated.md)
- [certificate](certificate.md)
- [x-509](x-509.md)
- [issue](issue.md)
- [x-509-public-key-certificate](x-509-public-key-certificate.md)
- [extension](extension.md)
- [value](value.md)
