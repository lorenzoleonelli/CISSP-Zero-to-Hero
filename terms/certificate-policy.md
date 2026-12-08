---
term: certificate policy
slug: certificate-policy
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), "A named set of rules
  that indicates the applicability of a certificate to a particular community and/or
  class of application with common security requirements." [X509] (Compare: CPS, security
  policy.) Example: U.S. DoD''s certificate policy [DoD7] defined four classes (i.e.,
  assurance levels) for X.509 public-key certificates and defines the applicability
  of those classes. (See: class 2.) Tutorial: A certificate policy can help a certificate
  user to decide whether a certificate should be trusted in a particular application.
  "For example, a particular certificate policy might indicate applicability of a
  type of certificate for the authentication of electronic data interchange transactions
  for the trading of goods within a given price range." [R3647] A v3 X.509 public-key
  certificate may have a "certificatePolicies" extension that lists certificate policies,
  recognized by the issuing CA, that apply to the certificate and govern its use.
  Each policy is denoted by an object identifier and may optionally have certificate
  policy qualifiers. (See: certificate profile.) Each SET certificate specifies at
  least one certificate policy, that of the SET root CA. SET uses certificate policy
  qualifiers to point to the actual policy statement and to add qualifying policies
  to the root policy. (See: SET qualifier.).'
aliases: []
related_terms:
- cps
- security-policy
- certificate-profile
- set-qualifier
- reference
- certificate
- application
- negative-control-security
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), "A named set of rules that indicates the applicability of a certificate to a particular community and/or class of application with common security requirements." [X509] (Compare: CPS, security policy.) Example: U.S. DoD's certificate policy [DoD7] defined four classes (i.e., assurance levels) for X.509 public-key certificates and defines the applicability of those classes. (See: class 2.) Tutorial: A certificate policy can help a certificate user to decide whether a certificate should be trusted in a particular application. "For example, a particular certificate policy might indicate applicability of a type of certificate for the authentication of electronic data interchange transactions for the trading of goods within a given price range." [R3647] A v3 X.509 public-key certificate may have a "certificatePolicies" extension that lists certificate policies, recognized by the issuing CA, that apply to the certificate and govern its use. Each policy is denoted by an object identifier and may optionally have certificate policy qualifiers. (See: certificate profile.) Each SET certificate specifies at least one certificate policy, that of the SET root CA. SET uses certificate policy qualifiers to point to the actual policy statement and to add qualifying policies to the root policy. (See: SET qualifier.).

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> ""A named set of rules that indicates the applicability of a certificate to a particular community and/or class of application with common security requirements." [X509] (Compare: CPS, security policy.) Example: U.S. DoD's certificate policy [DoD7] defined four classes (i.e., assurance levels) for X.509 public-key certificates and defines the applicability of those classes. (See: class 2.) Tutorial: A certificate policy can help a certificate user to decide whether a certificate should be trusted in a particular application. "For example, a particular certificate policy might indicate applicability of a type of certificate for the authentication of electronic data interchange transactions for the trading of goods within a given price range." [R3647] A v3 X.509 public-key certificate may have a "certificatePolicies" extension that lists certificate policies, recognized by the issuing CA, that apply to the certificate and govern its use. Each policy is denoted by an object identifier and may optionally have certificate policy qualifiers. (See: certificate profile.) Each SET certificate specifies at least one certificate policy, that of the SET root CA. SET uses certificate policy qualifiers to point to the actual policy statement and to add qualifying policies to the root policy. (See: SET qualifier.)"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [cps](cps.md)
- [security-policy](security-policy.md)
- [certificate-profile](certificate-profile.md)
- [set-qualifier](set-qualifier.md)
- [reference](reference.md)
- [certificate](certificate.md)
- [application](application.md)
- [negative-control-security](negative-control-security.md)
