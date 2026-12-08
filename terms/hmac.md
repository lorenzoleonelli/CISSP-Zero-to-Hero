---
term: HMAC
slug: hmac
manual_locked: false
summary: 'Per NIST CSRC (CNSSI 4009-2015, NISTIR 7711), a message authentication code
  that uses a cryptographic key in conjunction with a hash function. Per IETF RFC
  4949 (Informational / Cross-reference), a keyed hash [R2104] that can be based on
  any iterated cryptographic hash (e.g., MD5 or SHA-1), so that the cryptographic
  strength of HMAC depends on the properties of the selected cryptographic hash. (See:
  [R2202, R2403, R2404].) Derivation: Hash-based MAC. (Compare: CMAC.) Tutorial: Assume
  that H is a generic cryptographic hash in which a function is iterated on data blocks
  of length B bytes. L is the length of the of hash result of H. K is a secret key
  of length L <= K <= B. The values IPAD and OPAD are fixed strings used as inner
  and outer padding and defined as follows: IPAD = the byte 0x36 repeated B times,
  and OPAD = the byte 0x5C repeated B times. HMAC is computed by H(K XOR OPAD, H(K
  XOR IPAD, inputdata)). HMAC has the following goals: - To use available cryptographic
  hash functions without modification, particularly functions that perform well in
  software and for which software is freely and widely available. - To preserve the
  original performance of the selected hash without significant degradation. - To
  use and handle keys in a simple way. - To have a well-understood cryptographic analysis
  of the strength of the mechanism based on reasonable assumptions about the underlying
  hash function. - To enable easy replacement of the hash function in case a faster
  or stronger hash is found or required.'
aliases: []
related_terms:
- cmac
- mandatory-access-control-mac
- cryptographic-key
- hash-function
- reference
- keyed-hash
- cryptographic-hash
- sha-1
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, NISTIR 7711)
  url: https://csrc.nist.gov/glossary/term/hmac
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-108, NIST SP 800-56C)
  url: https://csrc.nist.gov/glossary/term/hmac
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/hmac
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (CNSSI 4009-2015, NISTIR 7711), a message authentication code that uses a cryptographic key in conjunction with a hash function. Per IETF RFC 4949 (Informational / Cross-reference), a keyed hash [R2104] that can be based on any iterated cryptographic hash (e.g., MD5 or SHA-1), so that the cryptographic strength of HMAC depends on the properties of the selected cryptographic hash. (See: [R2202, R2403, R2404].) Derivation: Hash-based MAC. (Compare: CMAC.) Tutorial: Assume that H is a generic cryptographic hash in which a function is iterated on data blocks of length B bytes. L is the length of the of hash result of H. K is a secret key of length L <= K <= B. The values IPAD and OPAD are fixed strings used as inner and outer padding and defined as follows: IPAD = the byte 0x36 repeated B times, and OPAD = the byte 0x5C repeated B times. HMAC is computed by H(K XOR OPAD, H(K XOR IPAD, inputdata)). HMAC has the following goals: - To use available cryptographic hash functions without modification, particularly functions that perform well in software and for which software is freely and widely available. - To preserve the original performance of the selected hash without significant degradation. - To use and handle keys in a simple way. - To have a well-understood cryptographic analysis of the strength of the mechanism based on reasonable assumptions about the underlying hash function. - To enable easy replacement of the hash function in case a faster or stronger hash is found or required.

## Authoritative Sources
### NIST CSRC — NIST CSRC (CNSSI 4009-2015, NISTIR 7711)
> "A message authentication code that uses a cryptographic key in conjunction with a hash function."
> Link: https://csrc.nist.gov/glossary/term/hmac

### NIST CSRC — NIST CSRC (NIST SP 800-108, NIST SP 800-56C)
> "Keyed-hash Message Authentication Code (as specified in FIPS 198-1)."
> Link: https://csrc.nist.gov/glossary/term/hmac

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
> "Keyed-Hash Message Authentication Code specified in [FIPS198]."
> Link: https://csrc.nist.gov/glossary/term/hmac

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A keyed hash [R2104] that can be based on any iterated cryptographic hash (e.g., MD5 or SHA-1), so that the cryptographic strength of HMAC depends on the properties of the selected cryptographic hash. (See: [R2202, R2403, R2404].) Derivation: Hash-based MAC. (Compare: CMAC.) Tutorial: Assume that H is a generic cryptographic hash in which a function is iterated on data blocks of length B bytes. L is the length of the of hash result of H. K is a secret key of length L <= K <= B. The values IPAD and OPAD are fixed strings used as inner and outer padding and defined as follows: IPAD = the byte 0x36 repeated B times, and OPAD = the byte 0x5C repeated B times. HMAC is computed by H(K XOR OPAD, H(K XOR IPAD, inputdata)). HMAC has the following goals: - To use available cryptographic hash functions without modification, particularly functions that perform well in software and for which software is freely and widely available. - To preserve the original performance of the selected hash without significant degradation. - To use and handle keys in a simple way. - To have a well-understood cryptographic analysis of the strength of the mechanism based on reasonable assumptions about the underlying hash function. - To enable easy replacement of the hash function in case a faster or stronger hash is found or required."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [cmac](cmac.md)
- [mandatory-access-control-mac](mandatory-access-control-mac.md)
- [cryptographic-key](cryptographic-key.md)
- [hash-function](hash-function.md)
- [reference](reference.md)
- [keyed-hash](keyed-hash.md)
- [cryptographic-hash](cryptographic-hash.md)
- [sha-1](sha-1.md)
