---
term: Triple Data Encryption Algorithm
slug: triple-data-encryption-algorithm
manual_locked: false
summary: 'Per NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022), an approved cryptographic
  algorithm that specifies both the DEA cryptographic engine employed by TDEA and
  the TDEA algorithm itself. Per IETF RFC 4949 (Informational / Cross-reference),
  a block cipher that transforms each 64-bit plaintext block by applying the DEA three
  successive times, using either two or three different keys for an effective key
  length of 112 or 168 bits. [A9052, SP67] Example: A variation proposed for IPsec''s
  ESP uses a 168-bit key, consisting of three independent 56-bit values used by the
  DEA, and a 64-bit initialization vector. Each datagram contains an IV to ensure
  that each received datagram can be decrypted even when other datagrams are dropped
  or a sequence of datagrams is reordered in transit. [R1851].'
aliases: []
related_terms:
- approved
- cryptographic-algorithm
- cryptographic
- algorithm
- reference
- block-cipher
- plaintext
- block
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
  url: https://csrc.nist.gov/glossary/term/triple_data_encryption_algorithm
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-20)
  url: https://csrc.nist.gov/glossary/term/triple_data_encryption_algorithm
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-20)
  url: https://csrc.nist.gov/glossary/term/triple_data_encryption_algorithm
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/triple_data_encryption_algorithm
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022), an approved cryptographic algorithm that specifies both the DEA cryptographic engine employed by TDEA and the TDEA algorithm itself. Per IETF RFC 4949 (Informational / Cross-reference), a block cipher that transforms each 64-bit plaintext block by applying the DEA three successive times, using either two or three different keys for an effective key length of 112 or 168 bits. [A9052, SP67] Example: A variation proposed for IPsec's ESP uses a 168-bit key, consisting of three independent 56-bit values used by the DEA, and a 64-bit initialization vector. Each datagram contains an IV to ensure that each received datagram can be decrypted even when other datagrams are dropped or a sequence of datagrams is reordered in transit. [R1851].

## Authoritative Sources
### NIST CSRC — NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
> "An approved cryptographic algorithm that specifies both the DEA cryptographic engine employed by TDEA and the TDEA algorithm itself."
> Link: https://csrc.nist.gov/glossary/term/triple_data_encryption_algorithm

### NIST CSRC — NIST CSRC (NIST SP 800-20)
> "The algorithm specified in FIPS PUB 46-3 –1999, Data Encryption Algorithm."
> Link: https://csrc.nist.gov/glossary/term/triple_data_encryption_algorithm

### NIST CSRC — NIST CSRC (NIST SP 800-20)
> "Triple Data Encryption Algorithm specified in FIPS 46-3"
> Link: https://csrc.nist.gov/glossary/term/triple_data_encryption_algorithm

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
> "Triple Data Encryption Algorithm; Triple DEA specified in [NIST SP 800-67]."
> Link: https://csrc.nist.gov/glossary/term/triple_data_encryption_algorithm

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A block cipher that transforms each 64-bit plaintext block by applying the DEA three successive times, using either two or three different keys for an effective key length of 112 or 168 bits. [A9052, SP67] Example: A variation proposed for IPsec's ESP uses a 168-bit key, consisting of three independent 56-bit values used by the DEA, and a 64-bit initialization vector. Each datagram contains an IV to ensure that each received datagram can be decrypted even when other datagrams are dropped or a sequence of datagrams is reordered in transit. [R1851]"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [approved](approved.md)
- [cryptographic-algorithm](cryptographic-algorithm.md)
- [cryptographic](cryptographic.md)
- [algorithm](algorithm.md)
- [reference](reference.md)
- [block-cipher](block-cipher.md)
- [plaintext](plaintext.md)
- [block](block.md)
