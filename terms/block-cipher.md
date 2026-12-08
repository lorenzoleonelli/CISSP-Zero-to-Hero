---
term: Block Cipher
slug: block-cipher
manual_locked: false
summary: 'Per SANS, a block cipher encrypts one block of data at a time. Per NIST
  CSRC (FIPS 197), a family of permutations of blocks that is parameterized by the
  key. Per IETF RFC 4949 (Informational / Cross-reference), an encryption algorithm
  that breaks plain text into fixed-size segments and uses the same key to transform
  each plaintext segment into a fixed-size segment of cipher text. Examples: AES,
  Blowfish, DEA, IDEA, RC2, and SKIPJACK. (See: block, mode. Compare: stream cipher.)
  Tutorial: A block cipher can be adapted to have a different external interface,
  such as that of a stream cipher, by using a mode of cryptographic operation to package
  the basic algorithm. (See: CBC, CCM, CFB, CMAC, CTR, DEA, ECB, OFB.).'
aliases: []
related_terms:
- block
- mode-of-operation-mode
- stream-cipher
- cbc
- ccm
- cfb
- cmac
- dea
- ecb
- ofb
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: NIST CSRC
  ref: NIST CSRC (FIPS 197)
  url: https://csrc.nist.gov/glossary/term/block_cipher
- name: NIST CSRC
  ref: NIST CSRC (NIST IR 8459)
  url: https://csrc.nist.gov/glossary/term/block_cipher
- name: NIST CSRC
  ref: NIST CSRC (NIST IR 8547)
  url: https://csrc.nist.gov/glossary/term/block_cipher
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-107 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/block_cipher
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-135 Rev. 1, NIST SP 800-38A)
  url: https://csrc.nist.gov/glossary/term/block_cipher
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-38B)
  url: https://csrc.nist.gov/glossary/term/block_cipher
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-38D, NIST SP 800-38F)
  url: https://csrc.nist.gov/glossary/term/block_cipher
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-90A Rev. 1)
  url: https://csrc.nist.gov/glossary/term/block_cipher
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, a block cipher encrypts one block of data at a time. Per NIST CSRC (FIPS 197), a family of permutations of blocks that is parameterized by the key. Per IETF RFC 4949 (Informational / Cross-reference), an encryption algorithm that breaks plain text into fixed-size segments and uses the same key to transform each plaintext segment into a fixed-size segment of cipher text. Examples: AES, Blowfish, DEA, IDEA, RC2, and SKIPJACK. (See: block, mode. Compare: stream cipher.) Tutorial: A block cipher can be adapted to have a different external interface, such as that of a stream cipher, by using a mode of cryptographic operation to package the basic algorithm. (See: CBC, CCM, CFB, CMAC, CTR, DEA, ECB, OFB.).

## Authoritative Sources
### SANS — SANS Glossary
> "A block cipher encrypts one block of data at a time."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### NIST CSRC — NIST CSRC (FIPS 197)
> "A family of permutations of blocks that is parameterized by the key."
> Link: https://csrc.nist.gov/glossary/term/block_cipher

### NIST CSRC — NIST CSRC (NIST IR 8459)
> "A family of functions and their inverse functions that is parameterized by cryptographic keys; the functions map bit strings of a fixed length to bit strings of the same length."
> Link: https://csrc.nist.gov/glossary/term/block_cipher

### NIST CSRC — NIST CSRC (NIST IR 8547)
> "An invertible symmetric-key cryptographic algorithm that transforms one block of information at a time using a cryptographic key. The resulting output block is the same length as the input block."
> Link: https://csrc.nist.gov/glossary/term/block_cipher

### NIST CSRC — NIST CSRC (NIST SP 800-107 Rev. 1)
> "An invertible symmetric-key cryptographic algorithm that operates on fixed-length blocks of input using a secret key and an unvarying transformation algorithm. The resulting output block is the same length as the input block."
> Link: https://csrc.nist.gov/glossary/term/block_cipher

### NIST CSRC — NIST CSRC (NIST SP 800-135 Rev. 1, NIST SP 800-38A)
> "A family of functions and their inverse functions that is parameterized by cryptographic keys; the functions map bit strings of a fixed length to bit strings of the same length."
> Link: https://csrc.nist.gov/glossary/term/block_cipher

### NIST CSRC — NIST CSRC (NIST SP 800-38B)
> "An algorithm for a parameterized family of permutations on bit strings of a fixed length."
> Link: https://csrc.nist.gov/glossary/term/block_cipher

### NIST CSRC — NIST CSRC (NIST SP 800-38D, NIST SP 800-38F)
> "A parameterized family of permutations on bit strings of a fixed length; the parameter that determines the permutation is a bit string called the key."
> Link: https://csrc.nist.gov/glossary/term/block_cipher

### NIST CSRC — NIST CSRC (NIST SP 800-90A Rev. 1)
> "A symmetric-key cryptographic algorithm that transforms one block of information at a time using a cryptographic key. For a block cipher algorithm, the length of the input block is the same as the length of the output block."
> Link: https://csrc.nist.gov/glossary/term/block_cipher

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "An encryption algorithm that breaks plain text into fixed-size segments and uses the same key to transform each plaintext segment into a fixed-size segment of cipher text. Examples: AES, Blowfish, DEA, IDEA, RC2, and SKIPJACK. (See: block, mode. Compare: stream cipher.) Tutorial: A block cipher can be adapted to have a different external interface, such as that of a stream cipher, by using a mode of cryptographic operation to package the basic algorithm. (See: CBC, CCM, CFB, CMAC, CTR, DEA, ECB, OFB.)"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [block](block.md)
- [mode-of-operation-mode](mode-of-operation-mode.md)
- [stream-cipher](stream-cipher.md)
- [cbc](cbc.md)
- [ccm](ccm.md)
- [cfb](cfb.md)
- [cmac](cmac.md)
- [dea](dea.md)
- [ecb](ecb.md)
- [ofb](ofb.md)
