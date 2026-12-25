---
term: Pseudorandom Number Generator (PRNG)
slug: pseudorandom-number-generator-prng
summary: A deterministic computational process that has one or more inputs called
  "seeds", and it outputs a sequence of values that appears to be random according
  to specified statistical tests. A cryptographic PRNG has the additional property
  that the output is unpredictable, given that the seed is not known.
summary_source: NIST CSRC (CNSSI 4009-2015)
aliases:
- PRNG
- Pseudo-Random Number Generator
related_terms: []
review_status: sourced
sources:
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015)
  url: https://csrc.nist.gov/glossary/term/prng
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-22 Rev. 1a)
  url: https://csrc.nist.gov/glossary/term/pseudorandom_number_generator
- name: CISA
  ref: CISA Glossary
  url: https://www.cisa.gov/
---

### NIST CSRC — NIST CSRC (CNSSI 4009-2015)
> A deterministic computational process that has one or more inputs called "seeds", and it outputs a sequence of values that appears to be random according to specified statistical tests. A cryptographic PRNG has the additional property that the output is unpredictable, given that the seed is not known.
> Link: https://csrc.nist.gov/glossary/term/prng

### NIST CSRC — NIST CSRC (NIST SP 800-22 Rev. 1a)
> A deterministic algorithm which, given a truly random binary sequence of length k, outputs a binary sequence of length l >> k which appears to be random. The input to the generator is called the seed, while the output is called a pseudorandom bit sequence.
> Link: https://csrc.nist.gov/glossary/term/pseudorandom_number_generator

### CISA — CISA Glossary
> A pseudorandom number generator (PRNG), also known as a deterministic random bit generator (DRBG), is an algorithm for generating a sequence of numbers whose properties approximate the properties of sequences of random numbers. The PRNG-generated sequence is not truly random, because it is completely determined by an initial value, called the PRNG's seed (which may include truly random values). Although sequences that are closer to truly random can be generated using hardware random number generators, pseudorandom number generators are important in practice for their speed in number generation and their reproducibility.
> Link: https://www.cisa.gov/
