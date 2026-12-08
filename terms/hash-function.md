---
term: hash function
slug: hash-function
manual_locked: false
summary: 'Per NIST CSRC (NIST SP 800-108r1), <p>A function that maps a bit string
  of arbitrary length to a fixed-length bit string. Approved hash functions satisfy
  the following properties:</p><p>i. (Collision resistance) It is computationally
  infeasible to find any two distinct inputs that map to the same output.</p><p>ii.
  (Preimage resistance) Given a randomly chosen target output, it is computationally
  infeasible to find any input that maps to that output. (This property is called
  the one-way property.)</p><p>iii. (Second preimage resistance) Given one input value,
  it is computationally infeasible to find a second (distinct) input value that maps
  to the same output as the first value.</p><p>This Recommendation uses the strength
  of the preimage resistance of a hash function as a contributing factor when determining
  the security strength provided by a key-derivation function.</p>. Per IETF RFC 4949,
  1. (I) A function H that maps an arbitrary, variable-length bit string, s, into
  a fixed-length string, h = H(s) (called the "hash result"). For most computing applications,
  it is desirable that given a string s with H(s) = h, any change to s that creates
  a different string s'' will result in an unpredictable hash result H(s'') that is,
  with high probability, not equal to H(s). 2. (O) "A (mathematical) function which
  maps values from a large (possibly very large) domain into a smaller range. A ''good''
  hash function is such that the results of applying the function to a (large) set
  of values in the domain will be evenly distributed (and apparently at random) over
  the range." [X509] Tutorial: A hash function operates on variable-length input (e.g.,
  a message or a file) and outputs a fixed-length output, which typically is much
  shorter than most input values. If the algorithm is "good" as described in the "O"
  definition, then the hash function may be a candidate for use in a security mechanism
  to detect accidental changes in data, but not necessarily for a mechanism to detect
  changes made by active wiretapping. (See: Tutorial under "checksum".) Security mechanisms
  require a "cryptographic hash function" (e.g., MD2, MD4, MD5, SHA-1, Snefru), i.e.,
  a good hash function that also has the one-way property and one of the two collision-free
  properties: - "One-way property": Given H and a hash result h = H(s), it is hard
  (i.e., computationally infeasible, "impossible") to find s. (Of course, given H
  and an input s, it must be relatively easy to compute the hash result H(s).) - "Weakly
  collision-free property": Given H and an input s, it is hard (i.e., computationally
  infeasible, "impossible") to find a different input, s'', such that H(s) = H(s'').
  - "Strongly collision-free property": Given H, it is hard to find any pair of inputs
  s and s'' such that H(s) = H(s''). If H produces a hash result N bits long, then
  to find an s'' where H(s'') = H(s) for a specific given s, the amount of computation
  required is O(2**n); i.e., it is necessary to try on the order of 2 to the power
  n values of s'' before finding a collision. However, to simply find any pair of
  values s and s'' that collide, the amount of computation required is only O(2**(n/2));
  i.e., after computing H(s) for 2 to the power n/2 randomly chosen values of s, the
  probability is greater than 1/2 that two of those values have the same hash result.
  (See: birthday attack.).'
aliases: []
related_terms:
- birthday-attack
- communicate-p-function
- bit-string
- approved
- collision-resistance
- infeasible
- preimage-resistance
- target
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-108r1)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56C Rev. 2)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (FIPS 186-5)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (FIPS 203, FIPS 204, FIPS 205)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-4)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-232)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-227)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST IR 8547)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-106)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-107 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-108)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-152)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-185)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56A Rev. 2, NIST SP 800-56B Rev. 1)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 4, NIST SP 800-57 Part 1 Rev. 5, NIST
    SP 800-57 Part 1 Rev. 3)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-90A Rev. 1)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56B Rev. 2)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56C)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-175B Rev. 1)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-175B Rev. 1)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 5)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 8202)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 3)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (FIPS 201)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/hash_function
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (NIST SP 800-108r1), <p>A function that maps a bit string of arbitrary length to a fixed-length bit string. Approved hash functions satisfy the following properties:</p><p>i. (Collision resistance) It is computationally infeasible to find any two distinct inputs that map to the same output.</p><p>ii. (Preimage resistance) Given a randomly chosen target output, it is computationally infeasible to find any input that maps to that output. (This property is called the one-way property.)</p><p>iii. (Second preimage resistance) Given one input value, it is computationally infeasible to find a second (distinct) input value that maps to the same output as the first value.</p><p>This Recommendation uses the strength of the preimage resistance of a hash function as a contributing factor when determining the security strength provided by a key-derivation function.</p>. Per IETF RFC 4949, 1. (I) A function H that maps an arbitrary, variable-length bit string, s, into a fixed-length string, h = H(s) (called the "hash result"). For most computing applications, it is desirable that given a string s with H(s) = h, any change to s that creates a different string s' will result in an unpredictable hash result H(s') that is, with high probability, not equal to H(s). 2. (O) "A (mathematical) function which maps values from a large (possibly very large) domain into a smaller range. A 'good' hash function is such that the results of applying the function to a (large) set of values in the domain will be evenly distributed (and apparently at random) over the range." [X509] Tutorial: A hash function operates on variable-length input (e.g., a message or a file) and outputs a fixed-length output, which typically is much shorter than most input values. If the algorithm is "good" as described in the "O" definition, then the hash function may be a candidate for use in a security mechanism to detect accidental changes in data, but not necessarily for a mechanism to detect changes made by active wiretapping. (See: Tutorial under "checksum".) Security mechanisms require a "cryptographic hash function" (e.g., MD2, MD4, MD5, SHA-1, Snefru), i.e., a good hash function that also has the one-way property and one of the two collision-free properties: - "One-way property": Given H and a hash result h = H(s), it is hard (i.e., computationally infeasible, "impossible") to find s. (Of course, given H and an input s, it must be relatively easy to compute the hash result H(s).) - "Weakly collision-free property": Given H and an input s, it is hard (i.e., computationally infeasible, "impossible") to find a different input, s', such that H(s) = H(s'). - "Strongly collision-free property": Given H, it is hard to find any pair of inputs s and s' such that H(s) = H(s'). If H produces a hash result N bits long, then to find an s' where H(s') = H(s) for a specific given s, the amount of computation required is O(2**n); i.e., it is necessary to try on the order of 2 to the power n values of s' before finding a collision. However, to simply find any pair of values s and s' that collide, the amount of computation required is only O(2**(n/2)); i.e., after computing H(s) for 2 to the power n/2 randomly chosen values of s, the probability is greater than 1/2 that two of those values have the same hash result. (See: birthday attack.).

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-108r1)
> "<p>A function that maps a bit string of arbitrary length to a fixed-length bit string. Approved hash functions satisfy the following properties:</p><p>i. (Collision resistance) It is computationally infeasible to find any two distinct inputs that map to the same output.</p><p>ii. (Preimage resistance) Given a randomly chosen target output, it is computationally infeasible to find any input that maps to that output. (This property is called the one-way property.)</p><p>iii. (Second preimage resistance) Given one input value, it is computationally infeasible to find a second (distinct) input value that maps to the same output as the first value.</p><p>This Recommendation uses the strength of the preimage resistance of a hash function as a contributing factor when determining the security strength provided by a key-derivation function.</p>"
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-56C Rev. 2)
> "<p>A function that maps a bit string of arbitrary length to a fixed-length bit string. Depending upon the relying application, the security strength that can be supported by a hash function is typically measured by the extent to which it possesses one or more of the following properties</p><p>1. (Collision resistance) It is computationally infeasible to find any two distinct inputs that map to the same output.</p><p>2. (Preimage resistance) Given a randomly chosen target output, it is computationally infeasible to find any input that maps to that output. (This property is called the one-way property.)</p><p>3. (Second preimage resistance) Given one input value, it is computationally infeasible to find a second (distinct) input value that maps to the same output as the first value.</p><p>This Recommendation uses the strength of the preimage resistance of a hash function as a contributing factor when determining the security strength provided by a key-derivation method.</p><p>Approved hash functions are specified in [FIPS 180] and [FIPS 202].</p>"
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (FIPS 186-5)
> "<p>A function on bit strings in which the length of the output is fixed. <strong>Approved</strong> hash functions (such as those specified in FIPS 180 and FIPS 202) are designed to satisfy the following properties:</p><p>1. (One-way) It is computationally infeasible to find any input that maps to any new pre-specified output</p><p>2. (Collision-resistant) It is computationally infeasible to find any two distinct inputs that map to the same output.</p>"
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (FIPS 203, FIPS 204, FIPS 205)
> "<p>A function on bit strings in which the length of the output is fixed. Approved hash functions (such as those specified in FIPS 180 and FIPS 202) are designed to satisfy the following properties:</p><p>1. (One-way) It is computationally infeasible to find any input that maps to any new pre-specified output.</p><p>2. (Collision-resistant) It is computationally infeasible to find any two distinct inputs that map to the same output.</p>"
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-63-4)
> "<p>A function that maps a bit string of arbitrary length to a fixed-length bit string. Approved hash functions satisfy the following properties</p><p>1. One-way — It is computationally infeasible to find any input that maps to any pre-specified output.</p><p>2. Collision-resistant — It is computationally infeasible to find any two distinct inputs that map to the same output.</p>"
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-232)
> "A mathematical function that maps a string of arbitrary length to a fixed-length string."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-227)
> "A function on arbitrarily long bit strings in which the length of the output is fixed. At a minimum, the hash function must be one-way and collision-resistant."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST IR 8547)
> "A function on bit strings in which the length of the output is fixed. Approved hash functions (such as those specified in FIPS 180 and FIPS 202) are designed to satisfy the following properties"
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-106)
> "A function that maps a bit string of arbitrary length to a fixed length bit string and is expected to have the following three properties: 1) Collision resistance (see Collision resistance), 2) Preimage resistance (see Preimage resistance) and 3) Second preimage resistance (see Second preimage resistance). Approved cryptographic hash functions are specified in [FIPS 180-3]."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-107 Rev. 1)
> "A function that maps a bit string of arbitrary length to a fixed-length bit string. The function is expected to have the following three properties:
1. Collision resistance (see Collision resistance),
2. Preimage resistance (see Preimage resistance) and
3. Second preimage resistance (see Second preimage resistance).
Approved hash functions are specified in [FIPS 180-4]."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-108)
> "A function that maps a bit string of arbitrary length to a fixed length bit string. Approved hash functions are designed to satisfy the following properties:
1. (One-way) It is computationally infeasible to find any input that maps to any pre-specified output, and
2. (Collision resistant) It is computationally infeasible to find any two distinct inputs that map to the same output.
Approved hash functions are specified in FIPS 180-3."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-152)
> "An algorithm that computes a numerical value (called the hash value) on a data file or electronic message that is used to represent that file or message, and depends on the entire contents of the file or message. A hash function can be considered to be a fingerprint of the file or message."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-185)
> "A function on bit strings in which the length of the output is fixed. The output often serves as a condensed representation of the input."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-56A Rev. 2, NIST SP 800-56B Rev. 1)
> "A function that maps a bit string of arbitrary length to a fixed-length bit string. Approved hash functions are expected to satisfy the following properties: 1. One-way: It is computationally infeasible to find any input that maps to any pre-specified output, and 2. Collision resistant: It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 4, NIST SP 800-57 Part 1 Rev. 5, NIST SP 800-57 Part 1 Rev. 3)
> "See Hash function."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "A function that maps a bit string of arbitrary length to a fixed-length bit string. Approved hash functions satisfy the following properties:
One-way - It is computationally infeasible to find any input that maps to any pre-specified output; and
Collision resistant - It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-90A Rev. 1)
> "A (mathematical) function that maps values from a large (possibly very large) domain into a smaller range. The function satisfies the following properties: 1. (One-way) It is computationally infeasible to find any input that maps to any pre-specified output; 2. (Collision free) It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-56B Rev. 2)
> "A function that maps a bit string of arbitrary length to a fixed-length bit string. Approved hash functions are expected to satisfy the following properties: 1. One-way: it is computationally infeasible to find any input that maps to any pre-specified output, and 2. Collision resistant: It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-56C)
> "A function that maps a bit string of arbitrary length to a fixed-length bit string. Approved hash functions are designed to satisfy the following properties:
1. (One-way) It is computationally infeasible to find any input that maps to any pre-specified output, and
2. (Collision resistant) It is computationally infeasible to find any two distinct inputs that map to the same output.
Approved hash functions are specified in FIPS 180."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
> "A function that maps a bit string of arbitrary (although bounded) length to a fixed-length bit string. Approved hash functions satisfy the following properties: 1. (One-way) It is computationally infeasible to find any input that maps to any pre-specified output, and 2. (Collision resistant) It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "A function that maps a bit string of arbitrary length to a fixed-length bit string. Approved hash functions satisfy the following properties: One-way - It is computationally infeasible to find any input that maps to any pre-specified output; and Collision resistant - It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-175B Rev. 1)
> "A function that maps a bit string of arbitrary length to a fixed-length bit string. Approved hash functions satisfy the following properties: 1. One-way – It is computationally infeasible to find any input that maps to any pre-specified output. 2. Collision resistant – It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-175B Rev. 1)
> "See cryptographic hash function."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 5)
> "A function that maps a bit string of arbitrary (although bounded) length to a fixed-length bit string. Approved hash functions satisfy the following properties: 1. (One-way) It is computationally infeasible to find any input that maps to any pre-specified output. 2. (Collision-resistant) It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NISTIR 8202)
> "A function that maps a bit string of arbitrary lenth to a fixed-length bit string."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 3)
> "A function that maps a bit string of arbitrary length to a fixed-length bit string. Approved hash functions satisfy the following properties: 1. (One-way) It is computationally infeasible to find any input that maps to any pre-specified output, and 2. (Collision resistant) It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (FIPS 201)
> "A function that maps a bit string of arbitrary length to a fixed length bit string. Approved hash functions satisfy the following properties:
1. One-Way. It is computationally infeasible to find any input that maps to any pre-specified output.
2. Collision Resistant. It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> "A function that maps a bit string of arbitrary length to a fixed length bit string. Approved hash functions satisfy the following properties: 1. (One-way) It is computationally infeasible to find any input that maps to any pre-specified output, and 2. (Collision resistant) It is computationally infeasible to find any two distinct inputs that map to the same output."
> Link: https://csrc.nist.gov/glossary/term/hash_function

### IETF RFC 4949 — IETF RFC 4949
> "1. (I) A function H that maps an arbitrary, variable-length bit string, s, into a fixed-length string, h = H(s) (called the "hash result"). For most computing applications, it is desirable that given a string s with H(s) = h, any change to s that creates a different string s' will result in an unpredictable hash result H(s') that is, with high probability, not equal to H(s). 2. (O) "A (mathematical) function which maps values from a large (possibly very large) domain into a smaller range. A 'good' hash function is such that the results of applying the function to a (large) set of values in the domain will be evenly distributed (and apparently at random) over the range." [X509] Tutorial: A hash function operates on variable-length input (e.g., a message or a file) and outputs a fixed-length output, which typically is much shorter than most input values. If the algorithm is "good" as described in the "O" definition, then the hash function may be a candidate for use in a security mechanism to detect accidental changes in data, but not necessarily for a mechanism to detect changes made by active wiretapping. (See: Tutorial under "checksum".) Security mechanisms require a "cryptographic hash function" (e.g., MD2, MD4, MD5, SHA-1, Snefru), i.e., a good hash function that also has the one-way property and one of the two collision-free properties: - "One-way property": Given H and a hash result h = H(s), it is hard (i.e., computationally infeasible, "impossible") to find s. (Of course, given H and an input s, it must be relatively easy to compute the hash result H(s).) - "Weakly collision-free property": Given H and an input s, it is hard (i.e., computationally infeasible, "impossible") to find a different input, s', such that H(s) = H(s'). - "Strongly collision-free property": Given H, it is hard to find any pair of inputs s and s' such that H(s) = H(s'). If H produces a hash result N bits long, then to find an s' where H(s') = H(s) for a specific given s, the amount of computation required is O(2**n); i.e., it is necessary to try on the order of 2 to the power n values of s' before finding a collision. However, to simply find any pair of values s and s' that collide, the amount of computation required is only O(2**(n/2)); i.e., after computing H(s) for 2 to the power n/2 randomly chosen values of s, the probability is greater than 1/2 that two of those values have the same hash result. (See: birthday attack.)"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [birthday-attack](birthday-attack.md)
- [communicate-p-function](communicate-p-function.md)
- [bit-string](bit-string.md)
- [approved](approved.md)
- [collision-resistance](collision-resistance.md)
- [infeasible](infeasible.md)
- [preimage-resistance](preimage-resistance.md)
- [target](target.md)
