---
term: Pseudorandom Number Generator (PRNG)
slug: pseudorandom-number-generator-prng
manual_locked: false
summary: A pseudorandom number generator (PRNG), also known as a deterministic random
  bit generator (DRBG), is an algorithm for generating a sequence of numbers whose
  properties approximate the properties of sequences of random numbers.
summary_source: CISA Glossary
aliases:
- Pseudorandom Number Generator
- PRNG
- Pseudo-Random Number Generator
- Deterministic Random Bit Generator
- Deterministic random bit generator (DRBG)
related_terms:
- deterministic-random-bit-generator
- algorithm
- random
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: CISA
  ref: CISA Glossary
  url: https://www.cisa.gov/
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015)
  url: https://csrc.nist.gov/glossary/term/prng
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-90A Rev. 1)
  url: https://csrc.nist.gov/glossary/term/prng
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-90A Rev. 1)
  url: https://csrc.nist.gov/glossary/term/pseudorandom_number_generator
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-90B)
  url: https://csrc.nist.gov/glossary/term/pseudorandom_number_generator
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/pseudorandom_number_generator
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 5)
  url: https://csrc.nist.gov/glossary/term/pseudorandom_number_generator
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 3)
  url: https://csrc.nist.gov/glossary/term/pseudorandom_number_generator
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### CISA — CISA Glossary
> "A pseudorandom number generator (PRNG), also known as a deterministic random bit generator (DRBG), is an algorithm for generating a sequence of numbers whose properties approximate the properties of sequences of random numbers. The PRNG-generated sequence is not truly random, because it is completely determined by an initial value, called the PRNG's seed (which may include truly random values). Although sequences that are closer to truly random can be generated using hardware random number generators, pseudorandom number generators are important in practice for their speed in number generation and their reproducibility."
> Link: https://www.cisa.gov/

### NIST CSRC — NIST CSRC (CNSSI 4009-2015)
> "A deterministic computational process that has one or more inputs called "seeds", and it outputs a sequence of values that appears to be random according to specified statistical tests. A cryptographic PRNG has the additional property that the output is unpredictable, given that the seed is not known."
> Link: https://csrc.nist.gov/glossary/term/prng

### NIST CSRC — NIST CSRC (NIST SP 800-90A Rev. 1)
> "See Deterministic Random Bit Generator."
> Link: https://csrc.nist.gov/glossary/term/prng

### NIST CSRC — NIST CSRC (NIST SP 800-90A Rev. 1)
> "An RBG that includes a DRBG mechanism and (at least initially) has access to a randomness source. The DRBG produces a sequence of bits from a secret initial value called a seed, along with other possible inputs. A DRBG is often called a Pseudorandom Number (or Bit) Generator. Contrast with NRBG."
> Link: https://csrc.nist.gov/glossary/term/pseudorandom_number_generator

### NIST CSRC — NIST CSRC (NIST SP 800-90B)
> "An RBG that includes a DRBG mechanism and (at least initially) has access to a source of entropy input. The DRBG produces a sequence of bits from a secret initial value called a seed, along with other possible inputs. A DRBG is often called a Pseudorandom Number (or Bit) Generator."
> Link: https://csrc.nist.gov/glossary/term/pseudorandom_number_generator

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
> "A random bit generator that includes a DRBG algorithm and (at least initially) has access to a source of randomness. The DRBG produces a sequence of bits from a secret initial value called a seed, along with other possible inputs. A cryptographic DRBG has the additional property that the output is unpredictable, given that the seed is not known. A DRBG is sometimes also called a Pseudo-random Number Generator (PRNG) or a deterministic random number generator."
> Link: https://csrc.nist.gov/glossary/term/pseudorandom_number_generator

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 5)
> "A random bit generator that includes a DRBG algorithm and (at least initially) has access to a source of randomness. The DRBG produces a sequence of bits from a secret initial value called a seed. A cryptographic DRBG has the additional property that the output is unpredictable given that the seed is not known. A DRBG is sometimes also called a pseudo-random number generator (PRNG) or a deterministic random number generator."
> Link: https://csrc.nist.gov/glossary/term/pseudorandom_number_generator

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 3)
> "An algorithm that produces a sequence of bits that are uniquely determined from an initial value called a seed. The output of the DRBG “appears” to be random, i.e., the output is statistically indistinguishable from random values. A cryptographic DRBG has the additional property that the output is unpredictable, given that the seed is not known. A DRBG is sometimes also called a Pseudo Random Number Generator (PRNG) or a deterministic random number generator."
> Link: https://csrc.nist.gov/glossary/term/pseudorandom_number_generator

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "See: secondary definition under "random number generator"."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [deterministic-random-bit-generator](deterministic-random-bit-generator.md)
- [algorithm](algorithm.md)
- [random](random.md)
