---
term: Hash chain
slug: hash-chain
manual_locked: false
summary: Per NIST CSRC (NISTIR 8202), an append-only data structure where data is
  bundled into data blocks that include a hash of the previous data block’s data within
  the newest data block. This data structure provides evidence of tampering because
  any modification to a data block will change the hash digest recorded by the following
  data block.
aliases: []
related_terms:
- block
- tampering
- hash-digest
review_status: sourced_draft
review_reasons: []
sources:
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 8202)
  url: https://csrc.nist.gov/glossary/term/hash_chain
---

## Summary
Per NIST CSRC (NISTIR 8202), an append-only data structure where data is bundled into data blocks that include a hash of the previous data block’s data within the newest data block. This data structure provides evidence of tampering because any modification to a data block will change the hash digest recorded by the following data block.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NISTIR 8202)
> "An append-only data structure where data is bundled into data blocks that include a hash of the previous data block’s data within the newest data block. This data structure provides evidence of tampering because any modification to a data block will change the hash digest recorded by the following data block."
> Link: https://csrc.nist.gov/glossary/term/hash_chain

## Related Terms
- [block](block.md)
- [tampering](tampering.md)
- [hash-digest](hash-digest.md)
