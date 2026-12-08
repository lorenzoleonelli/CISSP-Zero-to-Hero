---
term: Web of Trust
slug: web-of-trust
manual_locked: false
summary: 'Per SANS, a web of trust is the trust that naturally evolves as a user starts
  to trust other''s signatures, and the signatures that they trust. Per IETF RFC 4949
  (Deprecated usage), /PGP/ A PKI architecture in which each certificate user defines
  their own trust anchor(s) by depending on personal relationships. (See: trust anchor.
  Compare: hierarchical PKI, mesh PKI.) Deprecated Usage: IDOCs SHOULD NOT use this
  term except with reference to PGP. This term mixes concepts in potentially misleading
  ways; e.g., this architecture does not depend on World Wide Web technology. Instead
  of this term, IDOCs MAY use "trust- file PKI". (See: web, Web). Tutorial: This type
  of architecture does not usually include public repositories of certificates. Instead,
  each certificate user builds their own, private repository of trusted public keys
  by making personal judgments about being able to trust certain people to be holding
  properly certified keys of other people. It is this set of person-to-person relationships
  from which the architecture gets its name.'
aliases: []
related_terms:
- trust-anchor
- hierarchical-pki
- mesh-pki
- trust
- deprecated
- architecture
- certificate-user
- reference
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Deprecated usage)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, a web of trust is the trust that naturally evolves as a user starts to trust other's signatures, and the signatures that they trust. Per IETF RFC 4949 (Deprecated usage), /PGP/ A PKI architecture in which each certificate user defines their own trust anchor(s) by depending on personal relationships. (See: trust anchor. Compare: hierarchical PKI, mesh PKI.) Deprecated Usage: IDOCs SHOULD NOT use this term except with reference to PGP. This term mixes concepts in potentially misleading ways; e.g., this architecture does not depend on World Wide Web technology. Instead of this term, IDOCs MAY use "trust- file PKI". (See: web, Web). Tutorial: This type of architecture does not usually include public repositories of certificates. Instead, each certificate user builds their own, private repository of trusted public keys by making personal judgments about being able to trust certain people to be holding properly certified keys of other people. It is this set of person-to-person relationships from which the architecture gets its name.

## Authoritative Sources
### SANS — SANS Glossary
> "A web of trust is the trust that naturally evolves as a user starts to trust other's signatures, and the signatures that they trust."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### IETF RFC 4949 — IETF RFC 4949 (Deprecated usage)
> "/PGP/ A PKI architecture in which each certificate user defines their own trust anchor(s) by depending on personal relationships. (See: trust anchor. Compare: hierarchical PKI, mesh PKI.) Deprecated Usage: IDOCs SHOULD NOT use this term except with reference to PGP. This term mixes concepts in potentially misleading ways; e.g., this architecture does not depend on World Wide Web technology. Instead of this term, IDOCs MAY use "trust- file PKI". (See: web, Web). Tutorial: This type of architecture does not usually include public repositories of certificates. Instead, each certificate user builds their own, private repository of trusted public keys by making personal judgments about being able to trust certain people to be holding properly certified keys of other people. It is this set of person-to-person relationships from which the architecture gets its name."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [trust-anchor](trust-anchor.md)
- [hierarchical-pki](hierarchical-pki.md)
- [mesh-pki](mesh-pki.md)
- [trust](trust.md)
- [deprecated](deprecated.md)
- [architecture](architecture.md)
- [certificate-user](certificate-user.md)
- [reference](reference.md)
