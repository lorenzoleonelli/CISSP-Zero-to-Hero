---
term: S/Key
slug: s-key
manual_locked: false
summary: 'Per SANS, a security mechanism that uses a cryptographic hash function to
  generate a sequence of 64-bit, one-time passwords for remote user login. The client
  generates a one-time password by applying the MD4 cryptographic hash function multiple
  times to the user''s secret key. For each successive authentication of the user,
  the number of hash applications is reduced by one. Per IETF RFC 4949 (Informational
  / Cross-reference), a security mechanism that uses a cryptographic hash function
  to generate a sequence of 64-bit, one-time passwords for remote user login. [R1760]
  Tutorial: The client generates a one-time password by applying the MD4 cryptographic
  hash function multiple times to the user''s secret key. For each successive authentication
  of the user, the number of hash applications is reduced by one. (Thus, an intruder
  using wiretapping cannot compute a valid password from knowledge of one previously
  used.) The server verifies a password by hashing the currently presented password
  (or initialization value) one time and comparing the hash result with the previously
  presented password.'
aliases: []
related_terms:
- security-mechanism
- cryptographic-hash-function
- sequence
- login
- client
- password
- secret-key
- authentication
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, a security mechanism that uses a cryptographic hash function to generate a sequence of 64-bit, one-time passwords for remote user login. The client generates a one-time password by applying the MD4 cryptographic hash function multiple times to the user's secret key. For each successive authentication of the user, the number of hash applications is reduced by one. Per IETF RFC 4949 (Informational / Cross-reference), a security mechanism that uses a cryptographic hash function to generate a sequence of 64-bit, one-time passwords for remote user login. [R1760] Tutorial: The client generates a one-time password by applying the MD4 cryptographic hash function multiple times to the user's secret key. For each successive authentication of the user, the number of hash applications is reduced by one. (Thus, an intruder using wiretapping cannot compute a valid password from knowledge of one previously used.) The server verifies a password by hashing the currently presented password (or initialization value) one time and comparing the hash result with the previously presented password.

## Authoritative Sources
### SANS — SANS Glossary
> "A security mechanism that uses a cryptographic hash function to generate a sequence of 64-bit, one-time passwords for remote user login. The client generates a one-time password by applying the MD4 cryptographic hash function multiple times to the user's secret key. For each successive authentication of the user, the number of hash applications is reduced by one."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A security mechanism that uses a cryptographic hash function to generate a sequence of 64-bit, one-time passwords for remote user login. [R1760] Tutorial: The client generates a one-time password by applying the MD4 cryptographic hash function multiple times to the user's secret key. For each successive authentication of the user, the number of hash applications is reduced by one. (Thus, an intruder using wiretapping cannot compute a valid password from knowledge of one previously used.) The server verifies a password by hashing the currently presented password (or initialization value) one time and comparing the hash result with the previously presented password."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [security-mechanism](security-mechanism.md)
- [cryptographic-hash-function](cryptographic-hash-function.md)
- [sequence](sequence.md)
- [login](login.md)
- [client](client.md)
- [password](password.md)
- [secret-key](secret-key.md)
- [authentication](authentication.md)
