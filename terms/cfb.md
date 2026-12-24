---
term: CFB
slug: cfb
manual_locked: false
summary: 'A block cipher mode that enhances ECB mode by chaining together the blocks
  of cipher text it produces and operating on plaintext segments of variable length
  less than or equal to the block length. [FP081] (See: block cipher, [SP38A].) Tutorial:
  This mode operates by using the previously generated ciphertext segment as…'
summary_source: IETF RFC 4949 (Normative / Defined term)
aliases:
- cipher feedback (CFB)
- cipher feedback
related_terms:
- block-cipher
- cipher-text
- plaintext
- ciphertext
- segment
- ecb
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "See: cipher feedback."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> A block cipher mode that enhances ECB mode by chaining together the blocks of cipher text it produces and operating on plaintext segments of variable length less than or equal to the block length. [FP081] (See: block cipher, [SP38A].)
>
> Tutorial: This mode operates by using the previously generated ciphertext segment as the algorithm's input (i.e., by "feeding back" the cipher text) to generate an output block, and then combining (exclusive OR-ing) that output block with the next plaintext segment (block length or less) to form the next ciphertext segment.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [block-cipher](block-cipher.md)
- [cipher-text](cipher-text.md)
- [plaintext](plaintext.md)
- [ciphertext](ciphertext.md)
- [segment](segment.md)
- [ecb](ecb.md)
