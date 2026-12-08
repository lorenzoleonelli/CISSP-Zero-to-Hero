---
term: <em>Narrowest internal width</em>
slug: em-narrowest-internal-width-em
manual_locked: false
summary: Per NIST CSRC (NIST SP 800-90B), the maximum amount of information from the
  input that can affect the output. For example, if f(x) = SHA-1(x) || 01, and x consists
  of a string of 1000 binary bits, then the narrowest internal width of f(x) is 160
  bits (the SHA-1 output length), and the output width of f(x) is 162 bits (the 160
  bits from the SHA-1 operation, concatenated by 01).
aliases: []
related_terms:
- information
- sha-1
- string
- operation
review_status: sourced_draft
review_reasons: []
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-90B)
  url: https://csrc.nist.gov/glossary/term/narrowest_internal_width
---

## Summary
Per NIST CSRC (NIST SP 800-90B), the maximum amount of information from the input that can affect the output. For example, if f(x) = SHA-1(x) || 01, and x consists of a string of 1000 binary bits, then the narrowest internal width of f(x) is 160 bits (the SHA-1 output length), and the output width of f(x) is 162 bits (the 160 bits from the SHA-1 operation, concatenated by 01).

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-90B)
> "The maximum amount of information from the input that can affect the output. For example, if f(x) = SHA-1(x) || 01, and x consists of a string of 1000 binary bits, then the narrowest internal width of f(x) is 160 bits (the SHA-1 output length), and the output width of f(x) is 162 bits (the 160 bits from the SHA-1 operation, concatenated by 01)."
> Link: https://csrc.nist.gov/glossary/term/narrowest_internal_width

## Related Terms
- [information](information.md)
- [sha-1](sha-1.md)
- [string](string.md)
- [operation](operation.md)
