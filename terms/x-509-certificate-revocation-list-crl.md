---
term: X.509 certificate revocation list (CRL)
slug: x-509-certificate-revocation-list-crl
manual_locked: false
summary: 'Per IETF RFC 4949 (Normative / Defined term), a CRL in one of the formats
  defined by X.509 -- version 1 (v1) or version 2 (v2). (The v1 and v2 designations
  for an X.509 CRL are disjoint from the v1 and v2 designations for an X.509 public-
  key certificate, and from the v1 designation for an X.509 attribute certificate.)
  (See: certificate revocation.) Usage: IDOCs SHOULD NOT refer to an X.509 CRL as
  a digital certificate; however, note that an X.509 CRL does meet this Glossary''s
  definition of "digital certificate". That is, like a digital certificate, an X.509
  CRL makes an assertion and is signed by a CA. But instead of binding a key or other
  attributes to a subject, an X.509 CRL asserts that certain previously issued, X.509
  certificates have been revoked. Tutorial: An X.509 CRL contains a sequence of data
  items and has a digital signature computed on that sequence. Besides the signature,
  both v1 and v2 contain items 2 through 6b listed below. Version 2 contains item
  1 and may optionally contain 6c and 7. 1. version Optional. If present, identifies
  v2. 2. signature OID of the algorithm that signed CRL. 3. issuer DN of the issuer
  (the CA who signed). 4. thisUpdate A UTCTime value. 5. nextUpdate A UTCTime value.
  6. revokedCertificates 3-tuples of 6a, 6b, and (optional) 6c: 6a. userCertificate
  A certificate''s serial number. 6b. revocationDate UTCTime value for the revocation
  date. 6c. crlEntryExtensions Optional. 7. crlExtensions Optional.'
aliases:
- X.509 certificate revocation list
- CRL
related_terms:
- certificate-revocation
- x-509
- public
- certificate
- x-509-attribute-certificate
- digital-certificate
- assertion
- subject
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Normative / Defined term), a CRL in one of the formats defined by X.509 -- version 1 (v1) or version 2 (v2). (The v1 and v2 designations for an X.509 CRL are disjoint from the v1 and v2 designations for an X.509 public- key certificate, and from the v1 designation for an X.509 attribute certificate.) (See: certificate revocation.) Usage: IDOCs SHOULD NOT refer to an X.509 CRL as a digital certificate; however, note that an X.509 CRL does meet this Glossary's definition of "digital certificate". That is, like a digital certificate, an X.509 CRL makes an assertion and is signed by a CA. But instead of binding a key or other attributes to a subject, an X.509 CRL asserts that certain previously issued, X.509 certificates have been revoked. Tutorial: An X.509 CRL contains a sequence of data items and has a digital signature computed on that sequence. Besides the signature, both v1 and v2 contain items 2 through 6b listed below. Version 2 contains item 1 and may optionally contain 6c and 7. 1. version Optional. If present, identifies v2. 2. signature OID of the algorithm that signed CRL. 3. issuer DN of the issuer (the CA who signed). 4. thisUpdate A UTCTime value. 5. nextUpdate A UTCTime value. 6. revokedCertificates 3-tuples of 6a, 6b, and (optional) 6c: 6a. userCertificate A certificate's serial number. 6b. revocationDate UTCTime value for the revocation date. 6c. crlEntryExtensions Optional. 7. crlExtensions Optional.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "A CRL in one of the formats defined by X.509 -- version 1 (v1) or version 2 (v2). (The v1 and v2 designations for an X.509 CRL are disjoint from the v1 and v2 designations for an X.509 public- key certificate, and from the v1 designation for an X.509 attribute certificate.) (See: certificate revocation.) Usage: IDOCs SHOULD NOT refer to an X.509 CRL as a digital certificate; however, note that an X.509 CRL does meet this Glossary's definition of "digital certificate". That is, like a digital certificate, an X.509 CRL makes an assertion and is signed by a CA. But instead of binding a key or other attributes to a subject, an X.509 CRL asserts that certain previously issued, X.509 certificates have been revoked. Tutorial: An X.509 CRL contains a sequence of data items and has a digital signature computed on that sequence. Besides the signature, both v1 and v2 contain items 2 through 6b listed below. Version 2 contains item 1 and may optionally contain 6c and 7. 1. version Optional. If present, identifies v2. 2. signature OID of the algorithm that signed CRL. 3. issuer DN of the issuer (the CA who signed). 4. thisUpdate A UTCTime value. 5. nextUpdate A UTCTime value. 6. revokedCertificates 3-tuples of 6a, 6b, and (optional) 6c: 6a. userCertificate A certificate's serial number. 6b. revocationDate UTCTime value for the revocation date. 6c. crlEntryExtensions Optional. 7. crlExtensions Optional."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "A CRL in one of the formats defined by X.509 -- version 1 (v1) or version 2 (v2). (The v1 and v2 designations for an X.509 CRL are disjoint from the v1 and v2 designations for an X.509 public- key certificate, and from the v1 designation for an X.509 attribute certificate.) (See: certificate revocation.) Usage: IDOCs SHOULD NOT refer to an X.509 CRL as a digital certificate; however, note that an X.509 CRL does meet this Glossary's definition of "digital certificate". That is, like a digital certificate, an X.509 CRL makes an assertion and is signed by a CA. But instead of binding a key or other attributes to a subject, an X.509 CRL asserts that certain previously issued, X.509 certificates have been revoked. Tutorial: An X.509 CRL contains a sequence of data items and has a digital signature computed on that sequence. Besides the signature, both v1 and v2 contain items 2 through 6b listed below. Version 2 contains item 1 and may optionally contain 6c and 7. 1. version Optional. If present, identifies v2. 2. signature OID of the algorithm that signed CRL. 3. issuer DN of the issuer (the CA who signed). 4. thisUpdate A UTCTime value. 5. nextUpdate A UTCTime value. 6. revokedCertificates 3-tuples of 6a, 6b, and (optional) 6c: 6a. userCertificate A certificate's serial number. 6b. revocationDate UTCTime value for the revocation date. 6c. crlEntryExtensions Optional. 7. crlExtensions Optional."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [certificate-revocation](certificate-revocation.md)
- [x-509](x-509.md)
- [public](public.md)
- [certificate](certificate.md)
- [x-509-attribute-certificate](x-509-attribute-certificate.md)
- [digital-certificate](digital-certificate.md)
- [assertion](assertion.md)
- [subject](subject.md)
