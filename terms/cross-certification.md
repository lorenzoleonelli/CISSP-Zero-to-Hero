---
term: Cross-certification
slug: cross-certification
manual_locked: false
summary: 'Per NIST CSRC (NIST SP 800-57 Part 2 Rev.1), a process whereby two CAs establish
  a trust relationship between them by each CA signing a certificate containing the
  public key of the other CA. Per IETF RFC 4949 (Informational / Cross-reference),
  the act or process by which a CA in one PKI issues a public- key certificate to
  a CA in another PKI. [X509] (See: bridge CA.) Tutorial: X.509 says that a CA (say,
  CA1) may issue a "cross- certificate" in which the subject is another CA (say, CA2).
  X.509 calls CA2 the "subject CA" and calls CA1 an "intermediate CA", but this Glossary
  deprecates those terms. (See: intermediate CA, subject CA). Cross-certification
  of CA2 by CA1 appears similar to certification of a subordinate CA by a superior
  CA, but cross-certification involves a different concept. The "subordinate CA" concept
  applies when both CAs are in the same PKI, i.e., when either (a) CA1 and CA2 are
  under the same root or (b) CA1 is itself a root. The "cross-certification" concept
  applies in other cases: First, cross-certification applies when two CAs are in different
  PKIs, i.e., when CA1 and CA2 are under different roots, or perhaps are both roots
  themselves. Issuing the cross-certificate enables end entities certified under CA1
  in PK1 to construct the certification paths needed to validate the certificates
  of end entities certified under CA2 in PKI2. Sometimes, a pair of cross- certificates
  is issued -- by CA1 to CA2, and by CA2 to CA1 -- so that an end entity in either
  PKI can validate certificates issued in the other PKI. Second, X.509 says that two
  CAs in some complex, multi-CA PKI can cross-certify one another to shorten the certification
  paths constructed by end entities. Whether or not a CA may perform this or any other
  form of cross-certification, and how such certificates may be used by end entities,
  should be addressed by the local certificate policy and CPS.'
aliases: []
related_terms:
- bridge-ca
- intermediate-ca
- subject-ca
- process
- trust-relationship
- certificate
- public-key
- reference
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
  url: https://csrc.nist.gov/glossary/term/cross_certification
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (NIST SP 800-57 Part 2 Rev.1), a process whereby two CAs establish a trust relationship between them by each CA signing a certificate containing the public key of the other CA. Per IETF RFC 4949 (Informational / Cross-reference), the act or process by which a CA in one PKI issues a public- key certificate to a CA in another PKI. [X509] (See: bridge CA.) Tutorial: X.509 says that a CA (say, CA1) may issue a "cross- certificate" in which the subject is another CA (say, CA2). X.509 calls CA2 the "subject CA" and calls CA1 an "intermediate CA", but this Glossary deprecates those terms. (See: intermediate CA, subject CA). Cross-certification of CA2 by CA1 appears similar to certification of a subordinate CA by a superior CA, but cross-certification involves a different concept. The "subordinate CA" concept applies when both CAs are in the same PKI, i.e., when either (a) CA1 and CA2 are under the same root or (b) CA1 is itself a root. The "cross-certification" concept applies in other cases: First, cross-certification applies when two CAs are in different PKIs, i.e., when CA1 and CA2 are under different roots, or perhaps are both roots themselves. Issuing the cross-certificate enables end entities certified under CA1 in PK1 to construct the certification paths needed to validate the certificates of end entities certified under CA2 in PKI2. Sometimes, a pair of cross- certificates is issued -- by CA1 to CA2, and by CA2 to CA1 -- so that an end entity in either PKI can validate certificates issued in the other PKI. Second, X.509 says that two CAs in some complex, multi-CA PKI can cross-certify one another to shorten the certification paths constructed by end entities. Whether or not a CA may perform this or any other form of cross-certification, and how such certificates may be used by end entities, should be addressed by the local certificate policy and CPS.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
> "A process whereby two CAs establish a trust relationship between them by each CA signing a certificate containing the public key of the other CA."
> Link: https://csrc.nist.gov/glossary/term/cross_certification

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "The act or process by which a CA in one PKI issues a public- key certificate to a CA in another PKI. [X509] (See: bridge CA.) Tutorial: X.509 says that a CA (say, CA1) may issue a "cross- certificate" in which the subject is another CA (say, CA2). X.509 calls CA2 the "subject CA" and calls CA1 an "intermediate CA", but this Glossary deprecates those terms. (See: intermediate CA, subject CA). Cross-certification of CA2 by CA1 appears similar to certification of a subordinate CA by a superior CA, but cross-certification involves a different concept. The "subordinate CA" concept applies when both CAs are in the same PKI, i.e., when either (a) CA1 and CA2 are under the same root or (b) CA1 is itself a root. The "cross-certification" concept applies in other cases: First, cross-certification applies when two CAs are in different PKIs, i.e., when CA1 and CA2 are under different roots, or perhaps are both roots themselves. Issuing the cross-certificate enables end entities certified under CA1 in PK1 to construct the certification paths needed to validate the certificates of end entities certified under CA2 in PKI2. Sometimes, a pair of cross- certificates is issued -- by CA1 to CA2, and by CA2 to CA1 -- so that an end entity in either PKI can validate certificates issued in the other PKI. Second, X.509 says that two CAs in some complex, multi-CA PKI can cross-certify one another to shorten the certification paths constructed by end entities. Whether or not a CA may perform this or any other form of cross-certification, and how such certificates may be used by end entities, should be addressed by the local certificate policy and CPS."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [bridge-ca](bridge-ca.md)
- [intermediate-ca](intermediate-ca.md)
- [subject-ca](subject-ca.md)
- [process](process.md)
- [trust-relationship](trust-relationship.md)
- [certificate](certificate.md)
- [public-key](public-key.md)
- [reference](reference.md)
