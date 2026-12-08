---
term: Cryptographic hash function
slug: cryptographic-hash-function
manual_locked: false
summary: Per NIST CSRC (NIST SP 800-56C Rev. 2), <p>A function that maps a bit string
  of arbitrary length to a fixed-length bit string. Depending upon the relying application,
  the security strength that can be supported by a hash function is typically measured
  by the extent to which it possesses one or more of the following properties</p><p>1.
  (Collision resistance) It is computationally infeasible to find any two distinct
  inputs that map to the same output.</p><p>2. (Preimage resistance) Given a randomly
  chosen target output, it is computationally infeasible to find any input that maps
  to that output. (This property is called the one-way property.)</p><p>3. (Second
  preimage resistance) Given one input value, it is computationally infeasible to
  find a second (distinct) input value that maps to the same output as the first value.</p><p>This
  Recommendation uses the strength of the preimage resistance of a hash function as
  a contributing factor when determining the security strength provided by a key-derivation
  method.</p><p>Approved hash functions are specified in [FIPS 180] and [FIPS 202].</p>.
aliases: []
related_terms:
- communicate-p-function
- bit-string
- application
- negative-control-security
- strength
- hash-function
- collision-resistance
- infeasible
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56C Rev. 2)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
- name: NIST CSRC
  ref: NIST CSRC (FIPS 186-5)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-106)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-107 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-108)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-152)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56A Rev. 2, NIST SP 800-56B Rev. 1)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 4, NIST SP 800-57 Part 1 Rev. 5, NIST
    SP 800-57 Part 1 Rev. 3)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56B Rev. 2)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56C)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-175B Rev. 1)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-175B Rev. 1)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 5)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 8202)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 3)
  url: https://csrc.nist.gov/glossary/term/cryptographic_hash_function
---

## Summary
Per NIST CSRC (NIST SP 800-56C Rev. 2), <p>A function that maps a bit string of arbitrary length to a fixed-length bit string. Depending upon the relying application, the security strength that can be supported by a hash function is typically measured by the extent to which it possesses one or more of the following properties</p><p>1. (Collision resistance) It is computationally infeasible to find any two distinct inputs that map to the same output.</p><p>2. (Preimage resistance) Given a randomly chosen target output, it is computationally infeasible to find any input that maps to that output. (This property is called the one-way property.)</p><p>3. (Second preimage resistance) Given one input value, it is computationally infeasible to find a second (distinct) input value that maps to the same output as the first value.</p><p>This Recommendation uses the strength of the preimage resistance of a hash function as a contributing factor when determining the security strength provided by a key-derivation method.</p><p>Approved hash functions are specified in [FIPS 180] and [FIPS 202].</p>.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-56C Rev. 2)
> "<p>A function that maps a bit string of arbitrary length to a fixed-length bit string. Depending upon the relying application, the security strength that can be supported by a hash function is typically measured by the extent to which it possesses one or more of the following properties</p><p>1. (Collision resistance) It is computationally infeasible to find any two distinct inputs that map to the same output.</p><p>2. (Preimage resistance) Given a randomly chosen target output, it is computationally infeasible to find any input that maps to that output. (This property is called the one-way property.)</p><p>3. (Second preimage resistance) Given one input value, it is computationally infeasible to find a second (distinct) input value that maps to the same output as the first value.</p><p>This Recommendation uses the strength of the preimage resistance of a hash function as a contributing factor when determining the security strength provided by a key-derivation method.</p><p>Approved hash functions are specified in [FIPS 180] and [FIPS 202].</p>"
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

### NIST CSRC — NIST CSRC (FIPS 186-5)
> "<p>A function on bit strings in which the length of the output is fixed. <strong>Approved</strong> hash functions (such as those specified in FIPS 180 and FIPS 202) are designed to satisfy the following properties:</p><p>1. (One-way) It is computationally infeasible to find any input that maps to any new pre-specified output</p><p>2. (Collision-resistant) It is computationally infeasible to find any two distinct inputs that map to the same output.</p>"
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-106)
> "A function that maps a bit string of arbitrary length to a fixed length bit string and is expected to have the following three properties: 1) Collision resistance (see Collision resistance), 2) Preimage resistance (see Preimage resistance) and 3) Second preimage resistance (see Second preimage resistance). Approved cryptographic hash functions are specified in [FIPS 180-3]."
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-107 Rev. 1)
> "A function that maps a bit string of arbitrary length to a fixed-length bit string. The function is expected to have the following three properties:
1. Collision resistance (see Collision resistance),
2. Preimage resistance (see Preimage resistance) and
3. Second preimage resistance (see Second preimage resistance).
Approved hash functions are specified in [FIPS 180-4]."
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-108)
> "A function that maps a bit string of arbitrary length to a fixed length bit string. Approved hash functions are designed to satisfy the following properties:
1. (One-way) It is computationally infeasible to find any input that maps to any pre-specified output, and
2. (Collision resistant) It is computationally infeasible to find any two distinct inputs that map to the same output.
Approved hash functions are specified in FIPS 180-3."
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-152)
> "An algorithm that computes a numerical value (called the hash value) on a data file or electronic message that is used to represent that file or message, and depends on the entire contents of the file or message. A hash function can be considered to be a fingerprint of the file or message."
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-56A Rev. 2, NIST SP 800-56B Rev. 1)
> "A function that maps a bit string of arbitrary length to a fixed-length bit string. Approved hash functions are expected to satisfy the following properties: 1. One-way: It is computationally infeasible to find any input that maps to any pre-specified output, and 2. Collision resistant: It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 4, NIST SP 800-57 Part 1 Rev. 5, NIST SP 800-57 Part 1 Rev. 3)
> "See Hash function."
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-56B Rev. 2)
> "A function that maps a bit string of arbitrary length to a fixed-length bit string. Approved hash functions are expected to satisfy the following properties: 1. One-way: it is computationally infeasible to find any input that maps to any pre-specified output, and 2. Collision resistant: It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-56C)
> "A function that maps a bit string of arbitrary length to a fixed-length bit string. Approved hash functions are designed to satisfy the following properties:
1. (One-way) It is computationally infeasible to find any input that maps to any pre-specified output, and
2. (Collision resistant) It is computationally infeasible to find any two distinct inputs that map to the same output.
Approved hash functions are specified in FIPS 180."
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
> "A function that maps a bit string of arbitrary (although bounded) length to a fixed-length bit string. Approved hash functions satisfy the following properties: 1. (One-way) It is computationally infeasible to find any input that maps to any pre-specified output, and 2. (Collision resistant) It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-175B Rev. 1)
> "A function that maps a bit string of arbitrary length to a fixed-length bit string. Approved hash functions satisfy the following properties: 1. One-way – It is computationally infeasible to find any input that maps to any pre-specified output. 2. Collision resistant – It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-175B Rev. 1)
> "See cryptographic hash function."
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 5)
> "A function that maps a bit string of arbitrary (although bounded) length to a fixed-length bit string. Approved hash functions satisfy the following properties: 1. (One-way) It is computationally infeasible to find any input that maps to any pre-specified output. 2. (Collision-resistant) It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

### NIST CSRC — NIST CSRC (NISTIR 8202)
> "A function that maps a bit string of arbitrary lenth to a fixed-length bit string."
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 3)
> "A function that maps a bit string of arbitrary length to a fixed-length bit string. Approved hash functions satisfy the following properties: 1. (One-way) It is computationally infeasible to find any input that maps to any pre-specified output, and 2. (Collision resistant) It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/cryptographic_hash_function

## Related Terms
- [communicate-p-function](communicate-p-function.md)
- [bit-string](bit-string.md)
- [application](application.md)
- [negative-control-security](negative-control-security.md)
- [strength](strength.md)
- [hash-function](hash-function.md)
- [collision-resistance](collision-resistance.md)
- [infeasible](infeasible.md)
