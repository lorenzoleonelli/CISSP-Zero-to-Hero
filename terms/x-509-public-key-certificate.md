---
term: X.509 public-key certificate
slug: x-509-public-key-certificate
manual_locked: false
summary: 'Per IETF RFC 4949 (Normative / Defined term), a public-key certificate in
  one of the formats defined by X.509 -- version 1 (v1), version 2 (v2), or version
  3 (v3). (The v1 and v2 designations for an X.509 public-key certificate are disjoint
  from the v1 and v2 designations for an X.509 CRL, and from the v1 designation for
  an X.509 attribute certificate.) Tutorial: An X.509 public-key certificate contains
  a sequence of data items and has a digital signature computed on that sequence.
  Besides the signature, all three versions contain items 1 through 7 listed below.
  Only v2 and v3 certificates may also contain items 8 and 9, and only v3 may contain
  item 10. 1. version Identifies v1, v2, or v3. 2. serialNumber Certificate serial
  number; an integer assigned by the issuer. 3. signature OID of algorithm that was
  used to sign the certificate. 4. issuer DN of the issuer (the CA who signed). 5.
  validity Validity period; a pair of UTCTime values: "not before" and "not after".
  6. subject DN of entity who owns the public key. 7. subjectPublicKeyInfo Public
  key value and algorithm OID. 8. issuerUniqueIdentifier Defined for v2, v3; optional.
  9. subjectUniqueIdentifier Defined for v2, v2; optional. 10. extensions Defined
  only for v3; optional.'
aliases: []
related_terms:
- public
- certificate
- x-509
- x-509-attribute-certificate
- sequence
- digital-signature
- signature
- certificate-serial-number
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Normative / Defined term), a public-key certificate in one of the formats defined by X.509 -- version 1 (v1), version 2 (v2), or version 3 (v3). (The v1 and v2 designations for an X.509 public-key certificate are disjoint from the v1 and v2 designations for an X.509 CRL, and from the v1 designation for an X.509 attribute certificate.) Tutorial: An X.509 public-key certificate contains a sequence of data items and has a digital signature computed on that sequence. Besides the signature, all three versions contain items 1 through 7 listed below. Only v2 and v3 certificates may also contain items 8 and 9, and only v3 may contain item 10. 1. version Identifies v1, v2, or v3. 2. serialNumber Certificate serial number; an integer assigned by the issuer. 3. signature OID of algorithm that was used to sign the certificate. 4. issuer DN of the issuer (the CA who signed). 5. validity Validity period; a pair of UTCTime values: "not before" and "not after". 6. subject DN of entity who owns the public key. 7. subjectPublicKeyInfo Public key value and algorithm OID. 8. issuerUniqueIdentifier Defined for v2, v3; optional. 9. subjectUniqueIdentifier Defined for v2, v2; optional. 10. extensions Defined only for v3; optional.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "A public-key certificate in one of the formats defined by X.509 -- version 1 (v1), version 2 (v2), or version 3 (v3). (The v1 and v2 designations for an X.509 public-key certificate are disjoint from the v1 and v2 designations for an X.509 CRL, and from the v1 designation for an X.509 attribute certificate.) Tutorial: An X.509 public-key certificate contains a sequence of data items and has a digital signature computed on that sequence. Besides the signature, all three versions contain items 1 through 7 listed below. Only v2 and v3 certificates may also contain items 8 and 9, and only v3 may contain item 10. 1. version Identifies v1, v2, or v3. 2. serialNumber Certificate serial number; an integer assigned by the issuer. 3. signature OID of algorithm that was used to sign the certificate. 4. issuer DN of the issuer (the CA who signed). 5. validity Validity period; a pair of UTCTime values: "not before" and "not after". 6. subject DN of entity who owns the public key. 7. subjectPublicKeyInfo Public key value and algorithm OID. 8. issuerUniqueIdentifier Defined for v2, v3; optional. 9. subjectUniqueIdentifier Defined for v2, v2; optional. 10. extensions Defined only for v3; optional."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [public](public.md)
- [certificate](certificate.md)
- [x-509](x-509.md)
- [x-509-attribute-certificate](x-509-attribute-certificate.md)
- [sequence](sequence.md)
- [digital-signature](digital-signature.md)
- [signature](signature.md)
- [certificate-serial-number](certificate-serial-number.md)
