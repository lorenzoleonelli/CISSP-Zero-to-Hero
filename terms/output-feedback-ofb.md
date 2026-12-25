---
term: output feedback
slug: output-feedback-ofb
summary: 'A block cipher mode that modifies ECB mode to operate on plaintext segments
  of variable length less than or equal to the block length. [FP081] Tutorial: This
  mode operates by directly using the algorithm''s previously generated output block
  as the algorithm''s next input block (i.e., by "feeding back" the output block)…'
summary_source: IETF RFC 4949
aliases:
- OFB
related_terms:
- block-cipher
- electronic-codebook-ecb
- plaintext
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (N) A block cipher mode that modifies ECB mode to operate on plaintext segments of variable length less than or equal to the block length. [FP081] (See: block cipher, [SP38A].)
>
> Tutorial: This mode operates by directly using the algorithm's previously generated output block as the algorithm's next input block (i.e., by "feeding back" the output block) and combining (exclusive OR-ing) the output block with the next plaintext segment (of block length or less) to form the next ciphertext segment.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [block-cipher](block-cipher.md)
- [electronic-codebook-ecb](electronic-codebook-ecb.md)
- [plaintext](plaintext.md)
