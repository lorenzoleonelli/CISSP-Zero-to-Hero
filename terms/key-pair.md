---
term: key pair
slug: key-pair
manual_locked: false
summary: 'Per NIST CSRC (FIPS 203), a set of two keys with the property that one key
  can be made public while the other key must be kept private. In this standard, this
  could refer to either the (encapsulation key, decapsulation key) key pair of a KEM
  or the (encryption key, decryption key) key pair of a PKE. Per IETF RFC 4949 (Informational
  / Cross-reference), a set of mathematically related keys -- a public key and a private
  key -- that are used for asymmetric cryptography and are generated in a way that
  makes it computationally infeasible to derive the private key from knowledge of
  the public key. (See: Diffie-Hellman-Merkle, RSA.) Tutorial: A key pair''s owner
  discloses the public key to other system entities so they can use the key to (a)
  encrypt data, (b) verify a digital signature, or (c) generate a key with a key-
  agreement algorithm. The matching private key is kept secret by the owner, who uses
  it to (a'') decrypt data, (b'') generate a digital signature, or (c'') generate
  a key with a key-agreement algorithm.'
aliases: []
related_terms:
- diffie-hellman-merkle
- public
- encapsulation-key
- decapsulation-key
- encryption-key
- decryption-key
- reference
- public-key
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (FIPS 203)
  url: https://csrc.nist.gov/glossary/term/key_pair
- name: NIST CSRC
  ref: NIST CSRC (FIPS 204, FIPS 205)
  url: https://csrc.nist.gov/glossary/term/key_pair
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-227)
  url: https://csrc.nist.gov/glossary/term/key_pair
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, NIST SP 800-57 Part 2)
  url: https://csrc.nist.gov/glossary/term/key_pair
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-133, NIST SP 800-133 Rev.1, NIST SP 800-133 Rev. 2)
  url: https://csrc.nist.gov/glossary/term/key_pair
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-32)
  url: https://csrc.nist.gov/glossary/term/key_pair
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 4, NIST SP 800-57 Part 1 Rev. 5, NIST
    SP 800-56B Rev. 1, NIST SP 800-57 Part 1 Rev. 3)
  url: https://csrc.nist.gov/glossary/term/key_pair
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-89, FIPS 186-5)
  url: https://csrc.nist.gov/glossary/term/key_pair
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56B Rev. 2)
  url: https://csrc.nist.gov/glossary/term/key_pair
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
  url: https://csrc.nist.gov/glossary/term/key_pair
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-175B Rev. 1)
  url: https://csrc.nist.gov/glossary/term/key_pair
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (FIPS 203), a set of two keys with the property that one key can be made public while the other key must be kept private. In this standard, this could refer to either the (encapsulation key, decapsulation key) key pair of a KEM or the (encryption key, decryption key) key pair of a PKE. Per IETF RFC 4949 (Informational / Cross-reference), a set of mathematically related keys -- a public key and a private key -- that are used for asymmetric cryptography and are generated in a way that makes it computationally infeasible to derive the private key from knowledge of the public key. (See: Diffie-Hellman-Merkle, RSA.) Tutorial: A key pair's owner discloses the public key to other system entities so they can use the key to (a) encrypt data, (b) verify a digital signature, or (c) generate a key with a key- agreement algorithm. The matching private key is kept secret by the owner, who uses it to (a') decrypt data, (b') generate a digital signature, or (c') generate a key with a key-agreement algorithm.

## Authoritative Sources
### NIST CSRC — NIST CSRC (FIPS 203)
> "A set of two keys with the property that one key can be made public while the other key must be kept private. In this standard, this could refer to either the (encapsulation key, decapsulation key) key pair of a KEM or the (encryption key, decryption key) key pair of a PKE."
> Link: https://csrc.nist.gov/glossary/term/key_pair

### NIST CSRC — NIST CSRC (FIPS 204, FIPS 205)
> "A public key and its corresponding private key."
> Link: https://csrc.nist.gov/glossary/term/key_pair

### NIST CSRC — NIST CSRC (NIST SP 800-227)
> "A set of two keys with the property that one key can be made public, while the other key must be kept private. In this publication, this could refer to either the (encapsulation key, decapsulation key) key pair of a KEM or the (encryption key, decryption key) key pair of a public-key encryption (PKE) scheme."
> Link: https://csrc.nist.gov/glossary/term/key_pair

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, NIST SP 800-57 Part 2)
> "A public key and its corresponding private key; a key pair is used with a public key algorithm."
> Link: https://csrc.nist.gov/glossary/term/key_pair

### NIST CSRC — NIST CSRC (NIST SP 800-133, NIST SP 800-133 Rev.1, NIST SP 800-133 Rev. 2)
> "A private key and its corresponding public key; a key pair is used with an asymmetric-key (public-key) algorithm."
> Link: https://csrc.nist.gov/glossary/term/key_pair

### NIST CSRC — NIST CSRC (NIST SP 800-32)
> "Two mathematically related keys having the properties that (1) one key can be used to encrypt a message that can only be decrypted using the other key, and (ii) even knowing one key, it is computationally infeasible to discover the other key."
> Link: https://csrc.nist.gov/glossary/term/key_pair

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 4, NIST SP 800-57 Part 1 Rev. 5, NIST SP 800-56B Rev. 1, NIST SP 800-57 Part 1 Rev. 3)
> "A public key and its corresponding private key; a key pair is used with a public-key algorithm."
> Link: https://csrc.nist.gov/glossary/term/key_pair

### NIST CSRC — NIST CSRC (NIST SP 800-89, FIPS 186-5)
> "A public key and its corresponding private key."
> Link: https://csrc.nist.gov/glossary/term/key_pair

### NIST CSRC — NIST CSRC (NIST SP 800-56B Rev. 2)
> "See key-establishment key pair."
> Link: https://csrc.nist.gov/glossary/term/key_pair

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
> "A public key and its corresponding private key. A key pair is used with a public key algorithm."
> Link: https://csrc.nist.gov/glossary/term/key_pair

### NIST CSRC — NIST CSRC (NIST SP 800-175B Rev. 1)
> "A public key and its corresponding private key; a key pair is used with a public-key (asymmetric-key) algorithm."
> Link: https://csrc.nist.gov/glossary/term/key_pair

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A set of mathematically related keys -- a public key and a private key -- that are used for asymmetric cryptography and are generated in a way that makes it computationally infeasible to derive the private key from knowledge of the public key. (See: Diffie-Hellman-Merkle, RSA.) Tutorial: A key pair's owner discloses the public key to other system entities so they can use the key to (a) encrypt data, (b) verify a digital signature, or (c) generate a key with a key- agreement algorithm. The matching private key is kept secret by the owner, who uses it to (a') decrypt data, (b') generate a digital signature, or (c') generate a key with a key-agreement algorithm."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [diffie-hellman-merkle](diffie-hellman-merkle.md)
- [public](public.md)
- [encapsulation-key](encapsulation-key.md)
- [decapsulation-key](decapsulation-key.md)
- [encryption-key](encryption-key.md)
- [decryption-key](decryption-key.md)
- [reference](reference.md)
- [public-key](public-key.md)
