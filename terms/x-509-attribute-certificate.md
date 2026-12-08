---
term: X.509 attribute certificate
slug: x-509-attribute-certificate
manual_locked: false
summary: 'Per IETF RFC 4949 (Normative / Defined term), an attribute certificate in
  the version 1 (v1) format defined by X.509. (The v1 designation for an X.509 attribute
  certificate is disjoint from the v1 designation for an X.509 public-key certificate,
  and from the v1 designation for an X.509 CRL.) Tutorial: An X.509 attribute certificate
  has a "subject" field, but the attribute certificate is a separate data structure
  from that subject''s public-key certificate. A subject may have multiple attribute
  certificates associated with each of its public-key certificates, and an attribute
  certificate may be issued by a different CA than the one that issued the associated
  public-key certificate. An X.509 attribute certificate contains a sequence of data
  items and has a digital signature that is computed from that sequence. Besides the
  signature, an attribute certificate contains items 1 through 9 listed below: 1.
  version Identifies v1. 2. subject Is one of the following: 2a. baseCertificateID
  Issuer and serial number of an X.509 public-key certificate. 2b. subjectName DN
  of the subject. 3. issuer DN of the issuer (the CA who signed). 4. signature OID
  of algorithm that signed the cert. 5. serialNumber Certificate serial number; an
  integer assigned by the issuer. 6. attCertValidityPeriod Validity period; a pair
  of UTCTime values: "not before" and "not after". 7. attributes Sequence of attributes
  describing the subject. 8. issuerUniqueId Optional, when a DN is not sufficient.
  9. extensions Optional.'
aliases: []
related_terms:
- attribute-certificate
- x-509
- x-509-public-key-certificate
- subject
- public
- certificate
- attribute
- sequence
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Normative / Defined term), an attribute certificate in the version 1 (v1) format defined by X.509. (The v1 designation for an X.509 attribute certificate is disjoint from the v1 designation for an X.509 public-key certificate, and from the v1 designation for an X.509 CRL.) Tutorial: An X.509 attribute certificate has a "subject" field, but the attribute certificate is a separate data structure from that subject's public-key certificate. A subject may have multiple attribute certificates associated with each of its public-key certificates, and an attribute certificate may be issued by a different CA than the one that issued the associated public-key certificate. An X.509 attribute certificate contains a sequence of data items and has a digital signature that is computed from that sequence. Besides the signature, an attribute certificate contains items 1 through 9 listed below: 1. version Identifies v1. 2. subject Is one of the following: 2a. baseCertificateID Issuer and serial number of an X.509 public-key certificate. 2b. subjectName DN of the subject. 3. issuer DN of the issuer (the CA who signed). 4. signature OID of algorithm that signed the cert. 5. serialNumber Certificate serial number; an integer assigned by the issuer. 6. attCertValidityPeriod Validity period; a pair of UTCTime values: "not before" and "not after". 7. attributes Sequence of attributes describing the subject. 8. issuerUniqueId Optional, when a DN is not sufficient. 9. extensions Optional.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "An attribute certificate in the version 1 (v1) format defined by X.509. (The v1 designation for an X.509 attribute certificate is disjoint from the v1 designation for an X.509 public-key certificate, and from the v1 designation for an X.509 CRL.) Tutorial: An X.509 attribute certificate has a "subject" field, but the attribute certificate is a separate data structure from that subject's public-key certificate. A subject may have multiple attribute certificates associated with each of its public-key certificates, and an attribute certificate may be issued by a different CA than the one that issued the associated public-key certificate. An X.509 attribute certificate contains a sequence of data items and has a digital signature that is computed from that sequence. Besides the signature, an attribute certificate contains items 1 through 9 listed below: 1. version Identifies v1. 2. subject Is one of the following: 2a. baseCertificateID Issuer and serial number of an X.509 public-key certificate. 2b. subjectName DN of the subject. 3. issuer DN of the issuer (the CA who signed). 4. signature OID of algorithm that signed the cert. 5. serialNumber Certificate serial number; an integer assigned by the issuer. 6. attCertValidityPeriod Validity period; a pair of UTCTime values: "not before" and "not after". 7. attributes Sequence of attributes describing the subject. 8. issuerUniqueId Optional, when a DN is not sufficient. 9. extensions Optional."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [attribute-certificate](attribute-certificate.md)
- [x-509](x-509.md)
- [x-509-public-key-certificate](x-509-public-key-certificate.md)
- [subject](subject.md)
- [public](public.md)
- [certificate](certificate.md)
- [attribute](attribute.md)
- [sequence](sequence.md)
