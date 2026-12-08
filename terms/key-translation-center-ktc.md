---
term: Key Translation Center (KTC)
slug: key-translation-center-ktc
manual_locked: false
summary: 'Per NIST CSRC (NIST SP 800-57 Part 2 Rev.1), a key center that receives
  keys from one entity wrapped using a symmetric key shared with that entity, unwraps
  the wrapped keys and rewraps the keys using a symmetric key shared with another
  entity. Per IETF RFC 4949 (Informational / Cross-reference), a type of key center
  that implements a key-distribution protocol (based on symmetric cryptography) to
  convey keys between two (or more) parties who wish to communicate securely. (Compare:
  key distribution center.) Tutorial: A key translation center transfers keys for
  future communication between Bob and Alice, who (a) wish to communicate with each
  other but do not currently share keys, (b) each share a KEK with the center, and
  (c) have the ability to generate or acquire keys by themselves. Alice generates
  or acquires a set of keys for communication with Bob. Alice encrypts the set in
  the KEK she shares with the center and sends the encrypted set to the center. The
  center decrypts the set, reencrypts the set in the KEK it shares with Bob, and either
  (a) sends that reencrypted set to Alice for her to forward to Bob or (b) sends it
  directly to Bob (although direct distribution is not supported in the ANSI standard
  [A9017]).'
aliases:
- Key Translation Center
- KTC
related_terms:
- key-distribution-center-kdc
- key-center
- entity
- symmetric-key
- reference
- distribution
- protocol
- symmetric-cryptography
review_status: sourced_draft
review_reasons: []
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
  url: https://csrc.nist.gov/glossary/term/key_translation_center_ktc
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
  url: https://csrc.nist.gov/glossary/term/key_translation_center_ktc
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
  url: https://csrc.nist.gov/glossary/term/key_translation_center_ktc
---

## Summary
Per NIST CSRC (NIST SP 800-57 Part 2 Rev.1), a key center that receives keys from one entity wrapped using a symmetric key shared with that entity, unwraps the wrapped keys and rewraps the keys using a symmetric key shared with another entity. Per IETF RFC 4949 (Informational / Cross-reference), a type of key center that implements a key-distribution protocol (based on symmetric cryptography) to convey keys between two (or more) parties who wish to communicate securely. (Compare: key distribution center.) Tutorial: A key translation center transfers keys for future communication between Bob and Alice, who (a) wish to communicate with each other but do not currently share keys, (b) each share a KEK with the center, and (c) have the ability to generate or acquire keys by themselves. Alice generates or acquires a set of keys for communication with Bob. Alice encrypts the set in the KEK she shares with the center and sends the encrypted set to the center. The center decrypts the set, reencrypts the set in the KEK it shares with Bob, and either (a) sends that reencrypted set to Alice for her to forward to Bob or (b) sends it directly to Bob (although direct distribution is not supported in the ANSI standard [A9017]).

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
> "A key center that receives keys from one entity wrapped using a symmetric key shared with that entity, unwraps the wrapped keys and rewraps the keys using a symmetric key shared with another entity."
> Link: https://csrc.nist.gov/glossary/term/key_translation_center_ktc

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A type of key center that implements a key-distribution protocol (based on symmetric cryptography) to convey keys between two (or more) parties who wish to communicate securely. (Compare: key distribution center.) Tutorial: A key translation center transfers keys for future communication between Bob and Alice, who (a) wish to communicate with each other but do not currently share keys, (b) each share a KEK with the center, and (c) have the ability to generate or acquire keys by themselves. Alice generates or acquires a set of keys for communication with Bob. Alice encrypts the set in the KEK she shares with the center and sends the encrypted set to the center. The center decrypts the set, reencrypts the set in the KEK it shares with Bob, and either (a) sends that reencrypted set to Alice for her to forward to Bob or (b) sends it directly to Bob (although direct distribution is not supported in the ANSI standard [A9017])."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
> "A key center that receives keys from one entity wrapped using a symmetric key shared with that entity, unwraps the wrapped keys and rewraps the keys using a symmetric key shared with another entity."
> Link: https://csrc.nist.gov/glossary/term/key_translation_center_ktc

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
> "A key center that receives keys from one entity wrapped using a symmetric key shared with that entity, unwraps the wrapped keys and rewraps the keys using a symmetric key shared with another entity."
> Link: https://csrc.nist.gov/glossary/term/key_translation_center_ktc

## Related Terms
- [key-distribution-center-kdc](key-distribution-center-kdc.md)
- [key-center](key-center.md)
- [entity](entity.md)
- [symmetric-key](symmetric-key.md)
- [reference](reference.md)
- [distribution](distribution.md)
- [protocol](protocol.md)
- [symmetric-cryptography](symmetric-cryptography.md)
