---
term: S/Key
slug: s-key
manual_locked: false
summary: A security mechanism that uses a cryptographic hash function to generate
  a sequence of 64-bit, one-time passwords for remote user login. The client generates
  a one-time password by applying the MD4 cryptographic hash function multiple times
  to the user's secret key.
summary_source: SANS Glossary
aliases: []
related_terms:
- mechanism
- cryptographic-hash-function
- client
- one-time-password
- secret-key
- md4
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

### SANS — SANS Glossary
> "A security mechanism that uses a cryptographic hash function to generate a sequence of 64-bit, one-time passwords for remote user login. The client generates a one-time password by applying the MD4 cryptographic hash function multiple times to the user's secret key. For each successive authentication of the user, the number of hash applications is reduced by one."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> A security mechanism that uses a cryptographic hash function to generate a sequence of 64-bit, one-time passwords for remote user login. [R1760]
>
> Tutorial: The client generates a one-time password by applying the MD4 cryptographic hash function multiple times to the user's secret key. For each successive authentication of the user, the number of hash applications is reduced by one. (Thus, an intruder using wiretapping cannot compute a valid password from knowledge of one previously used.) The server verifies a password by hashing the currently presented password (or initialization value) one time and comparing the hash result with the previously presented password.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [mechanism](mechanism.md)
- [cryptographic-hash-function](cryptographic-hash-function.md)
- [client](client.md)
- [one-time-password](one-time-password.md)
- [secret-key](secret-key.md)
- [md4](md4.md)
