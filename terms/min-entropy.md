---
term: min-entropy
slug: min-entropy
manual_locked: false
summary: Per NIST CSRC (NIST IR 8427), a lower bound on the entropy of a random variable.
  The precise formulation for min-entropy is&nbsp;<span class="math-tex">\((-\log_{2}
  \max p_{i})\)</span>&nbsp;for a discrete distribution having probabilities&nbsp;<span
  class="math-tex">\(p_{1},...,p_{k}\)</span>. Min-entropy is often used as a measure
  of the unpredictability of a random variable.
aliases: []
related_terms:
- metadata-bound
- entropy
- random-variable
- distribution
- value
- information
- event
- attacker
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST IR 8427)
  url: https://csrc.nist.gov/glossary/term/min_entropy
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-90A Rev. 1)
  url: https://csrc.nist.gov/glossary/term/min_entropy
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-90B)
  url: https://csrc.nist.gov/glossary/term/min_entropy
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-133 Rev. 2)
  url: https://csrc.nist.gov/glossary/term/min_entropy
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/min_entropy
---

## Summary
Per NIST CSRC (NIST IR 8427), a lower bound on the entropy of a random variable. The precise formulation for min-entropy is&nbsp;<span class="math-tex">\((-\log_{2} \max p_{i})\)</span>&nbsp;for a discrete distribution having probabilities&nbsp;<span class="math-tex">\(p_{1},...,p_{k}\)</span>. Min-entropy is often used as a measure of the unpredictability of a random variable.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST IR 8427)
> "A lower bound on the entropy of a random variable. The precise formulation for min-entropy is&nbsp;<span class="math-tex">\((-\log_{2} \max p_{i})\)</span>&nbsp;for a discrete distribution having probabilities&nbsp;<span class="math-tex">\(p_{1},...,p_{k}\)</span>. Min-entropy is often used as a measure of the unpredictability of a random variable."
> Link: https://csrc.nist.gov/glossary/term/min_entropy

### NIST CSRC — NIST CSRC (NIST SP 800-90A Rev. 1)
> "The min-entropy (in bits) of a random variable X is the largest value m having the property that each observation of X provides at least m bits of information (i.e., the min-entropy of X is the greatest lower bound for the information content of potential observations of X). The min-entropy of a random variable is a lower bound on its entropy. The precise formulation for min-entropy is −(log2 max pi) for a discrete distribution having n possible outputs with probabilities p1,…, pn. Min-entropy is often used as a worst-case measure of the unpredictability of a random variable. Also see [NIST SP 800-90B]."
> Link: https://csrc.nist.gov/glossary/term/min_entropy

### NIST CSRC — NIST CSRC (NIST SP 800-90B)
> "The min-entropy (in bits) of a random variable X is the largest value m having the property that each observation of X provides at least m bits of information (i.e., the min-entropy of X is the greatest lower bound for the information content of potential observations of X). The min-entropy of a random variable is a lower bound on its entropy. The precise formulation for min-entropy is (log2 max pi) for a discrete distribution having probabilities p1,...,pk. Min-entropy is often used as a worst-case measure of the unpredictability of a random variable."
> Link: https://csrc.nist.gov/glossary/term/min_entropy

### NIST CSRC — NIST CSRC (NIST SP 800-133 Rev. 2)
> "The min-entropy (in bits) of a random variable X is the largest value m having the property that each observation of X provides at least m bits of information (i.e., the min-entropy of X is the greatest lower bound for the information content of potential observations of X). The min-entropy of a random variable is a lower bound on its entropy. The precise formulation for min-entropy is - log2 (max pi) for a discrete distribution having event probabilities p1,..., pk. Min-entropy is often used as a worst-case measure of the unpredictability of a random variable."
> Link: https://csrc.nist.gov/glossary/term/min_entropy

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> "A measure of the difficulty that an Attacker has to guess the most commonly chosen password used in a system. In this document, entropy is stated in bits. When a password has n-bits of min-entropy then an Attacker requires as many trials to find a user with that password as is needed to guess an n-bit random quantity. The Attacker is assumed to know the most commonly used password(s). See Appendix A."
> Link: https://csrc.nist.gov/glossary/term/min_entropy

## Related Terms
- [metadata-bound](metadata-bound.md)
- [entropy](entropy.md)
- [random-variable](random-variable.md)
- [distribution](distribution.md)
- [value](value.md)
- [information](information.md)
- [event](event.md)
- [attacker](attacker.md)
