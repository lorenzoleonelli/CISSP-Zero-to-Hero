---
term: subordinate DN
slug: subordinate-dn
manual_locked: false
summary: Per IETF RFC 4949 (Informational / Cross-reference), an X.500 DN is subordinate
  to another X.500 DN if it begins with a set of attributes that is the same as the
  entire second DN except for the terminal attribute of the second DN (which is usually
  the name of a CA). For example, the DN <C=FooLand, O=Gov, OU=Treasurer, CN=DukePinchpenny>
  is subordinate to the DN <C=FooLand, O=Gov, CN=KingFooCA>.
aliases: []
related_terms:
- reference
- x-500
- attribute
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), an X.500 DN is subordinate to another X.500 DN if it begins with a set of attributes that is the same as the entire second DN except for the terminal attribute of the second DN (which is usually the name of a CA). For example, the DN <C=FooLand, O=Gov, OU=Treasurer, CN=DukePinchpenny> is subordinate to the DN <C=FooLand, O=Gov, CN=KingFooCA>.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "An X.500 DN is subordinate to another X.500 DN if it begins with a set of attributes that is the same as the entire second DN except for the terminal attribute of the second DN (which is usually the name of a CA). For example, the DN <C=FooLand, O=Gov, OU=Treasurer, CN=DukePinchpenny> is subordinate to the DN <C=FooLand, O=Gov, CN=KingFooCA>."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [reference](reference.md)
- [x-500](x-500.md)
- [attribute](attribute.md)
