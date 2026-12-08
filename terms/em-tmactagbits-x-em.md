---
term: <em>TMacTagBits(X)</em>
slug: em-tmactagbits-x-em
manual_locked: false
summary: Per NIST CSRC (NIST SP 800-56B Rev. 2), a truncation function that outputs
  the most significant (i.e., leftmost) MacTagBits bits of the input string, X, when
  the bit length of X is greater than MacTagBits; otherwise, the function outputs
  X. For example, T2(1011) = 10, T3(1011) = 101, and T4(1011) = 1011.
aliases: []
related_terms:
- truncation
- communicate-p-function
- mactagbits
- string
- bit-length
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56B Rev. 2)
  url: https://csrc.nist.gov/glossary/term/tmactagbits_x
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56B Rev. 1)
  url: https://csrc.nist.gov/glossary/term/tmactagbits_x
---

## Summary
Per NIST CSRC (NIST SP 800-56B Rev. 2), a truncation function that outputs the most significant (i.e., leftmost) MacTagBits bits of the input string, X, when the bit length of X is greater than MacTagBits; otherwise, the function outputs X. For example, T2(1011) = 10, T3(1011) = 101, and T4(1011) = 1011.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-56B Rev. 2)
> "A truncation function that outputs the most significant (i.e., leftmost) MacTagBits bits of the input string, X, when the bit length of X is greater than MacTagBits; otherwise, the function outputs X. For example, T2(1011) = 10, T3(1011) = 101, and T4(1011) = 1011."
> Link: https://csrc.nist.gov/glossary/term/tmactagbits_x

### NIST CSRC — NIST CSRC (NIST SP 800-56B Rev. 1)
> "A truncation function that outputs the most significant (i.e., leftmost) MacTagBits bits of the input string, X, when the bit length of X is greater than MacTagBits; otherwise, the function outputs X. For example, T2(1011)=10, T3(1011)=101, and T4(1011)=1011."
> Link: https://csrc.nist.gov/glossary/term/tmactagbits_x

## Related Terms
- [truncation](truncation.md)
- [communicate-p-function](communicate-p-function.md)
- [mactagbits](mactagbits.md)
- [string](string.md)
- [bit-length](bit-length.md)
