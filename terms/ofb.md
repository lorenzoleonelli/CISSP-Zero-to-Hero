---
term: OFB
slug: ofb
manual_locked: false
summary: 'A block cipher mode that modifies ECB mode to operate on plaintext segments
  of variable length less than or equal to the block length. [FP081] (See: block cipher,
  [SP38A].) Tutorial: This mode operates by directly using the algorithm''s previously
  generated output block as the algorithm''s next input block (i.e., by…'
summary_source: IETF RFC 4949 (Normative / Defined term)
aliases:
- output feedback (OFB)
- output feedback
related_terms:
- block-cipher
- plaintext
- algorithm
- output-block
- input-block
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
> "See: output feedback."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> A block cipher mode that modifies ECB mode to operate on plaintext segments of variable length less than or equal to the block length. [FP081] (See: block cipher, [SP38A].)
>
> Tutorial: This mode operates by directly using the algorithm's previously generated output block as the algorithm's next input block (i.e., by "feeding back" the output block) and combining (exclusive OR-ing) the output block with the next plaintext segment (of block length or less) to form the next ciphertext segment.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [block-cipher](block-cipher.md)
- [plaintext](plaintext.md)
- [algorithm](algorithm.md)
- [output-block](output-block.md)
- [input-block](input-block.md)
- [ecb](ecb.md)
