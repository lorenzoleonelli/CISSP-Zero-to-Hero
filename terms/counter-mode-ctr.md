---
term: counter mode (CTR)
slug: counter-mode-ctr
manual_locked: false
summary: 'A block cipher mode that enhances ECB mode by ensuring that each encrypted
  block is different from every other block encrypted under the same key. [SP38A]
  (See: block cipher.) Tutorial: This mode operates by first encrypting a generated
  sequence of blocks, called "counters", that are separate from the input sequence…'
summary_source: IETF RFC 4949 (Normative / Defined term)
aliases:
- counter mode
- CTR
related_terms:
- block-cipher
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
> A block cipher mode that enhances ECB mode by ensuring that each encrypted block is different from every other block encrypted under the same key. [SP38A] (See: block cipher.)
>
> Tutorial: This mode operates by first encrypting a generated sequence of blocks, called "counters", that are separate from the input sequence of plaintext blocks which the mode is intended to protect. The resulting sequence of encrypted counters is exclusive-ORed with the sequence of plaintext blocks to produce the final ciphertext output blocks. The sequence of counters must have the property that each counter is different from every other counter for all of the plain text that is encrypted under the same key.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "See: counter mode."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [block-cipher](block-cipher.md)
- [ecb](ecb.md)
