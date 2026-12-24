---
term: Data Authentication Algorithm, data authentication algorithm
slug: data-authentication-algorithm-data-authentication-algorithm
manual_locked: false
summary: /capitalized/ The ANSI standard for a keyed hash function that is equivalent
  to DES cipher block chaining with IV = 0. [A9009] 2. (D) /not capitalized/ Synonym
  for some kind of "checksum".
summary_source: IETF RFC 4949
aliases: []
related_terms:
- keyed-hash
- cbc
- checksum
- american-national-standards-institute-ansi
- data-encryption-standard-des
review_status: sourced_draft
review_reasons: []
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
- [keyed-hash](keyed-hash.md)
- [cbc](cbc.md)
- [checksum](checksum.md)
- [american-national-standards-institute-ansi](american-national-standards-institute-ansi.md)
- [data-encryption-standard-des](data-encryption-standard-des.md)
