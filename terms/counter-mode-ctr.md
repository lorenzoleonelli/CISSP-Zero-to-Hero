---
term: Counter Mode (CTR)
slug: counter-mode-ctr
summary: 'A block cipher mode that enhances ECB mode by ensuring that each encrypted
  block is different from every other block encrypted under the same key. [SP38A]
  Tutorial: This mode operates by first encrypting a generated sequence of blocks,
  called "counters", that are separate from the input sequence of plaintext blocks…'
summary_source: IETF RFC 4949
aliases:
- CTR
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
> (N) A block cipher mode that enhances ECB mode by ensuring that each encrypted block is different from every other block encrypted under the same key. [SP38A] (See: block cipher.)
>
> Tutorial: This mode operates by first encrypting a generated sequence of blocks, called "counters", that are separate from the input sequence of plaintext blocks which the mode is intended to protect. The resulting sequence of encrypted counters is exclusive-ORed with the sequence of plaintext blocks to produce the final ciphertext output blocks. The sequence of counters must have the property that each counter is different from every other counter for all of the plain text that is encrypted under the same key.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [block-cipher](block-cipher.md)
- [electronic-codebook-ecb](electronic-codebook-ecb.md)
- [plaintext](plaintext.md)
