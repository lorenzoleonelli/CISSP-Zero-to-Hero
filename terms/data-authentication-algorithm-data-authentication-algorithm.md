---
term: Data Authentication Algorithm, data authentication algorithm
slug: data-authentication-algorithm-data-authentication-algorithm
summary: The ANSI standard for a keyed hash function that is equivalent to DES cipher
  block chaining with IV = 0. [A9009]
summary_source: IETF RFC 4949
aliases: []
related_terms:
- hash-function
- data-encryption-standard-des
- cipher-block-chaining-cbc
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> 1. (N) /capitalized/ The ANSI standard for a keyed hash function that is equivalent to DES cipher block chaining with IV = 0. [A9009]
>
> 2. (D) /not capitalized/ Synonym for some kind of "checksum".
>
> Deprecated Term: IDOCs SHOULD NOT use the uncapitalized form "data authentication algorithm" as a synonym for any kind of checksum, regardless of whether or not the checksum is based on a hash. Instead, use "checksum", "Data Authentication Code", "error detection code", "hash", "keyed hash", "Message Authentication Code", "protected checksum", or some other specific term, depending on what is meant.
>
> The uncapitalized term can be confused with the Data Authentication Code and also mixes concepts in a potentially misleading way. The word "authentication" is misleading because the checksum may be used to perform a data integrity function rather than a data origin authentication function.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [hash-function](hash-function.md)
- [data-encryption-standard-des](data-encryption-standard-des.md)
- [cipher-block-chaining-cbc](cipher-block-chaining-cbc.md)
