---
term: seal
slug: seal
manual_locked: false
summary: 'Per IETF RFC 4949, 1. (I) To use asymmetric cryptography to encrypt plain
  text with a public key in such a way that only the holder of the matching private
  key can learn what was the plain text. [Chau] (Compare: shroud, wrap.) Deprecated
  Usage: An IDOC SHOULD NOT use this term with definition 1 unless the IDOC includes
  the definition, because the definition is not widely known and the concept can be
  expressed by using other, standard terms. Instead, use "salt and encrypt" or other
  terminology that is specific with regard to the mechanism being used. Tutorial:
  The definition does *not* say "only the holder of the matching private key can decrypt
  the ciphertext to learn what was the plaintext"; sealing is stronger than that.
  If Alice simply encrypts a plaintext P with a public key K to produce ciphertext
  C = K(P), then if Bob guesses that P = X, Bob could verify the guess by checking
  whether K(P) = K(X). To "seal" P and block Bob''s guessing attack, Alice could attach
  a long string R of random bits to P before encrypting to produce C = K(P,R); if
  Bob guesses that P = X, Bob can only test the guess by also guessing R. (See: salt.)
  2. (D) To use cryptography to provide data integrity service for a data object.
  (See: sign.) Deprecated Definition: IDOCs SHOULD NOT use this term with definition
  2. Instead, use a term that is more specific with regard to the mechanism used to
  provide the data integrity service; e.g., use "sign" when the mechanism is digital
  signature.'
aliases: []
related_terms:
- shroud
- wrap
- salt
- sign
- asymmetric-cryptography
- encrypt
- plain-text
- public-key
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949, 1. (I) To use asymmetric cryptography to encrypt plain text with a public key in such a way that only the holder of the matching private key can learn what was the plain text. [Chau] (Compare: shroud, wrap.) Deprecated Usage: An IDOC SHOULD NOT use this term with definition 1 unless the IDOC includes the definition, because the definition is not widely known and the concept can be expressed by using other, standard terms. Instead, use "salt and encrypt" or other terminology that is specific with regard to the mechanism being used. Tutorial: The definition does *not* say "only the holder of the matching private key can decrypt the ciphertext to learn what was the plaintext"; sealing is stronger than that. If Alice simply encrypts a plaintext P with a public key K to produce ciphertext C = K(P), then if Bob guesses that P = X, Bob could verify the guess by checking whether K(P) = K(X). To "seal" P and block Bob's guessing attack, Alice could attach a long string R of random bits to P before encrypting to produce C = K(P,R); if Bob guesses that P = X, Bob can only test the guess by also guessing R. (See: salt.) 2. (D) To use cryptography to provide data integrity service for a data object. (See: sign.) Deprecated Definition: IDOCs SHOULD NOT use this term with definition 2. Instead, use a term that is more specific with regard to the mechanism used to provide the data integrity service; e.g., use "sign" when the mechanism is digital signature.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949
> "1. (I) To use asymmetric cryptography to encrypt plain text with a public key in such a way that only the holder of the matching private key can learn what was the plain text. [Chau] (Compare: shroud, wrap.) Deprecated Usage: An IDOC SHOULD NOT use this term with definition 1 unless the IDOC includes the definition, because the definition is not widely known and the concept can be expressed by using other, standard terms. Instead, use "salt and encrypt" or other terminology that is specific with regard to the mechanism being used. Tutorial: The definition does *not* say "only the holder of the matching private key can decrypt the ciphertext to learn what was the plaintext"; sealing is stronger than that. If Alice simply encrypts a plaintext P with a public key K to produce ciphertext C = K(P), then if Bob guesses that P = X, Bob could verify the guess by checking whether K(P) = K(X). To "seal" P and block Bob's guessing attack, Alice could attach a long string R of random bits to P before encrypting to produce C = K(P,R); if Bob guesses that P = X, Bob can only test the guess by also guessing R. (See: salt.) 2. (D) To use cryptography to provide data integrity service for a data object. (See: sign.) Deprecated Definition: IDOCs SHOULD NOT use this term with definition 2. Instead, use a term that is more specific with regard to the mechanism used to provide the data integrity service; e.g., use "sign" when the mechanism is digital signature."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [shroud](shroud.md)
- [wrap](wrap.md)
- [salt](salt.md)
- [sign](sign.md)
- [asymmetric-cryptography](asymmetric-cryptography.md)
- [encrypt](encrypt.md)
- [plain-text](plain-text.md)
- [public-key](public-key.md)
