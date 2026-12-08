---
term: Condition coverage
slug: condition-coverage
manual_locked: false
summary: Per NIST CSRC (NISTIR 7878), the percentage of conditions within decision
  expressions that have been evaluated to both true and false. Note that 100% condition
  coverage does not guarantee 100% decision coverage. For example, “if (A || B) {do
  something} else {do something else}” is tested with [0 1], [1 0], then A and B will
  both have been evaluated to 0 and 1, but the else branch will not be taken because
  neither test leaves both A and B false.
aliases: []
related_terms:
- coverage
review_status: sourced_draft
review_reasons: []
sources:
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 7878)
  url: https://csrc.nist.gov/glossary/term/condition_coverage
---

## Summary
Per NIST CSRC (NISTIR 7878), the percentage of conditions within decision expressions that have been evaluated to both true and false. Note that 100% condition coverage does not guarantee 100% decision coverage. For example, “if (A || B) {do something} else {do something else}” is tested with [0 1], [1 0], then A and B will both have been evaluated to 0 and 1, but the else branch will not be taken because neither test leaves both A and B false.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NISTIR 7878)
> "The percentage of conditions within decision expressions that have been evaluated to both true and false. Note that 100% condition coverage does not guarantee 100% decision coverage. For example, “if (A || B) {do something} else {do something else}” is tested with [0 1], [1 0], then A and B will both have been evaluated to 0 and 1, but the else branch will not be taken because neither test leaves both A and B false."
> Link: https://csrc.nist.gov/glossary/term/condition_coverage

## Related Terms
- [coverage](coverage.md)
