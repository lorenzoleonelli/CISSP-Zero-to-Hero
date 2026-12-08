---
term: keyed hash
slug: keyed-hash
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), a cryptographic hash
  (e.g., [R1828]) in which the mapping to a hash result is varied by a second input
  parameter that is a cryptographic key. (See: checksum.) Tutorial: If the input data
  object is changed, a new, corresponding hash result cannot be correctly computed
  without knowledge of the secret key. Thus, the secret key protects the hash result
  so it can be used as a checksum even when there is a threat of an active attack
  on the data. There are two basic types of keyed hash: - A function based on a keyed
  encryption algorithm. Example: Data Authentication Code. - A function based on a
  keyless hash that is enhanced by combining (e.g., by concatenating) the input data
  object parameter with a key parameter before mapping to the hash result. Example:
  HMAC.'
aliases: []
related_terms:
- checksum
- reference
- cryptographic-hash
- mapping
- hash-result
- parameter
- cryptographic-key
- object
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), a cryptographic hash (e.g., [R1828]) in which the mapping to a hash result is varied by a second input parameter that is a cryptographic key. (See: checksum.) Tutorial: If the input data object is changed, a new, corresponding hash result cannot be correctly computed without knowledge of the secret key. Thus, the secret key protects the hash result so it can be used as a checksum even when there is a threat of an active attack on the data. There are two basic types of keyed hash: - A function based on a keyed encryption algorithm. Example: Data Authentication Code. - A function based on a keyless hash that is enhanced by combining (e.g., by concatenating) the input data object parameter with a key parameter before mapping to the hash result. Example: HMAC.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A cryptographic hash (e.g., [R1828]) in which the mapping to a hash result is varied by a second input parameter that is a cryptographic key. (See: checksum.) Tutorial: If the input data object is changed, a new, corresponding hash result cannot be correctly computed without knowledge of the secret key. Thus, the secret key protects the hash result so it can be used as a checksum even when there is a threat of an active attack on the data. There are two basic types of keyed hash: - A function based on a keyed encryption algorithm. Example: Data Authentication Code. - A function based on a keyless hash that is enhanced by combining (e.g., by concatenating) the input data object parameter with a key parameter before mapping to the hash result. Example: HMAC."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [checksum](checksum.md)
- [reference](reference.md)
- [cryptographic-hash](cryptographic-hash.md)
- [mapping](mapping.md)
- [hash-result](hash-result.md)
- [parameter](parameter.md)
- [cryptographic-key](cryptographic-key.md)
- [object](object.md)
