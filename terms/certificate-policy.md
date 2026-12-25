---
term: Certificate Policy
slug: certificate-policy
summary: A named set of rules that indicates the applicability of a certificate to
  a particular community and/or class of application with common security requirements.
summary_source: NIST CSRC (CNSSI 4009-2022)
aliases:
- CP
related_terms: []
review_status: sourced
sources:
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2022)
  url: https://csrc.nist.gov/glossary/term/cp
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-15)
  url: https://csrc.nist.gov/glossary/term/cp
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
  url: https://csrc.nist.gov/glossary/term/cp
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### NIST CSRC — NIST CSRC (CNSSI 4009-2022)
> A named set of rules that indicates the applicability of a certificate to a particular community and/or class of application with common security requirements. For example, a particular CP might indicate applicability of a type of certificate to the authentication of parties engaging in business-to-business transactions for the trading of goods or services within a given price range.
> Link: https://csrc.nist.gov/glossary/term/cp

### NIST CSRC — NIST CSRC (NIST SP 800-15)
> A named set of rules that indicates the applicability of a certificate to a particular community and/or class of application with common security requirements. For example, a particular certificate policy might indicate applicability of a type of certificate to the authentication of electronic data interchange transactions for the trading of goods within a given price range.
> Link: https://csrc.nist.gov/glossary/term/cp

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
> A named set of rules that indicate the applicability of a certificate to a particular community and/or class of applications with common security requirements.
> Link: https://csrc.nist.gov/glossary/term/cp

### IETF RFC 4949 — IETF RFC 4949
> (I) "A named set of rules that indicates the applicability of a certificate to a particular community and/or class of application with common security requirements." [X509] (Compare: CPS, security policy.)
>
> Example: U.S. DoD's certificate policy [DoD7] defined four classes (i.e., assurance levels) for X.509 public-key certificates and defines the applicability of those classes. (See: class 2.)
>
> Tutorial: A certificate policy can help a certificate user to decide whether a certificate should be trusted in a particular application. "For example, a particular certificate policy might indicate applicability of a type of certificate for the authentication of electronic data interchange transactions for the trading of goods within a given price range." [R3647]
>
> A v3 X.509 public-key certificate may have a "certificatePolicies" extension that lists certificate policies, recognized by the issuing CA, that apply to the certificate and govern its use. Each policy is denoted by an object identifier and may optionally have certificate policy qualifiers. (See: certificate profile.)
>
> Each SET certificate specifies at least one certificate policy, that of the SET root CA. SET uses certificate policy qualifiers to point to the actual policy statement and to add qualifying policies to the root policy. (See: SET qualifier.)
> Link: https://datatracker.ietf.org/doc/html/rfc4949
