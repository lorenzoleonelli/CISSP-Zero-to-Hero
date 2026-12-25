---
term: cipher feedback
slug: cipher-feedback-cfb
summary: 'A block cipher mode that enhances ECB mode by chaining together the blocks
  of cipher text it produces and operating on plaintext segments of variable length
  less than or equal to the block length. [FP081] Tutorial: This mode operates by
  using the previously generated ciphertext segment as the algorithm''s input (i.e.…'
summary_source: IETF RFC 4949
aliases:
- CFB
related_terms:
- block-cipher
- electronic-codebook-ecb
- ciphertext
- plaintext
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (N) A block cipher mode that enhances ECB mode by chaining together the blocks of cipher text it produces and operating on plaintext segments of variable length less than or equal to the block length. [FP081] (See: block cipher, [SP38A].)
>
> Tutorial: This mode operates by using the previously generated ciphertext segment as the algorithm's input (i.e., by "feeding back" the cipher text) to generate an output block, and then combining (exclusive OR-ing) that output block with the next plaintext segment (block length or less) to form the next ciphertext segment.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [block-cipher](block-cipher.md)
- [electronic-codebook-ecb](electronic-codebook-ecb.md)
- [ciphertext](ciphertext.md)
- [plaintext](plaintext.md)
