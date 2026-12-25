---
term: subordinate DN
slug: subordinate-dn
summary: An X.500 DN is subordinate to another X.500 DN if it begins with a set of
  attributes that is the same as the entire second DN except for the terminal attribute
  of the second DN (which is usually the name of a CA).
summary_source: IETF RFC 4949
aliases: []
related_terms:
- certificate-authority-ca
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (I) An X.500 DN is subordinate to another X.500 DN if it begins with a set of attributes that is the same as the entire second DN except for the terminal attribute of the second DN (which is usually the name of a CA). For example, the DN <C=FooLand, O=Gov, OU=Treasurer, CN=DukePinchpenny> is subordinate to the DN <C=FooLand, O=Gov, CN=KingFooCA>.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [certificate-authority-ca](certificate-authority-ca.md)
