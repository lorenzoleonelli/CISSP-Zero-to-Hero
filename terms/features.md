---
term: Features
slug: features
manual_locked: false
summary: Per NIST CSRC (NIST SP 800-168), the basic elements through which artifacts
  are compared. Comparison of two features always yields a binary {0, 1} outcome indicating
  a match or non-match; because features are defined as the most basic comparison
  unit that the algorithm considers, partial matches are not permitted. Generally,
  a feature can be any value derived from an artifact. Each approximate matching algorithm
  must define the structure of its features and the method by which they are derived.
  For example, an algorithm might define a feature as a (byte, offset) pair produced
  by reading the value of a byte and storing it along with the offset at which it
  was read.
aliases: []
related_terms:
- comparison
- outcome
- match
- algorithm
- value
- matching
review_status: sourced_draft
review_reasons: []
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-168)
  url: https://csrc.nist.gov/glossary/term/features
---

## Summary
Per NIST CSRC (NIST SP 800-168), the basic elements through which artifacts are compared. Comparison of two features always yields a binary {0, 1} outcome indicating a match or non-match; because features are defined as the most basic comparison unit that the algorithm considers, partial matches are not permitted. Generally, a feature can be any value derived from an artifact. Each approximate matching algorithm must define the structure of its features and the method by which they are derived. For example, an algorithm might define a feature as a (byte, offset) pair produced by reading the value of a byte and storing it along with the offset at which it was read.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-168)
> "The basic elements through which artifacts are compared. Comparison of two features always yields a binary {0, 1} outcome indicating a match or non-match; because features are defined as the most basic comparison unit that the algorithm considers, partial matches are not permitted. Generally, a feature can be any value derived from an artifact. Each approximate matching algorithm must define the structure of its features and the method by which they are derived. For example, an algorithm might define a feature as a (byte, offset) pair produced by reading the value of a byte and storing it along with the offset at which it was read."
> Link: https://csrc.nist.gov/glossary/term/features

## Related Terms
- [comparison](comparison.md)
- [outcome](outcome.md)
- [match](match.md)
- [algorithm](algorithm.md)
- [value](value.md)
- [matching](matching.md)
