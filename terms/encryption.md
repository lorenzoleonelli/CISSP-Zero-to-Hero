---
term: Encryption
slug: encryption
manual_locked: false
summary: 'Per SANS, cryptographic transformation of data (called "plaintext") into
  a form (called "cipher text") that conceals the data''s original meaning to prevent
  it from being known or used. Per CISA, the process of converting plaintext into
  ciphertext using cryptographic techniques to prevent unauthorized access to sensitive
  information. Per NIST CSRC (NIST SP 800-175A), the process of transforming plaintext
  into ciphertext for the purpose of security or privacy. Per IETF RFC 4949, 1. (I)
  Cryptographic transformation of data (called "plain text") into a different form
  (called "cipher text") that conceals the data''s original meaning and prevents the
  original form from being used. The corresponding reverse process is "decryption",
  a transformation that restores encrypted data to its original form. (See: cryptography.)
  2. (O) "The cryptographic transformation of data to produce ciphertext." [I7498-2]
  Usage: For this concept, IDOCs SHOULD use the verb "to encrypt" (and related variations:
  encryption, decrypt, and decryption). However, because of cultural biases involving
  human burial, some international documents (particularly ISO and CCITT standards)
  avoid "to encrypt" and instead use the verb "to encipher" (and related variations:
  encipherment, decipher, decipherment). Tutorial: Usually, the plaintext input to
  an encryption operation is clear text. But in some cases, the plain text may be
  cipher text that was output from another encryption operation. (See: superencryption.)
  Encryption and decryption involve a mathematical algorithm for transforming data.
  Besides the data to be transformed, the algorithm has one or more inputs that are
  control parameters: (a) a key that varies the transformation and, in some cases,
  (b) an IV that establishes the starting state of the algorithm.'
aliases: []
related_terms:
- cryptography
- superencryption
- cryptographic
- transformation
- plaintext
- cipher-text
- process
- ciphertext
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: CISA
  ref: CISA Glossary
  url: https://www.cisa.gov/
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-175A)
  url: https://csrc.nist.gov/glossary/term/encryption
- name: NIST CSRC
  ref: NIST CSRC (NIST IR 8459)
  url: https://csrc.nist.gov/glossary/term/encryption
- name: NIST CSRC
  ref: NIST CSRC (NIST IR 8547)
  url: https://csrc.nist.gov/glossary/term/encryption
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022, NIST SP 800-12 Rev. 1, NIST SP
    1800-21B)
  url: https://csrc.nist.gov/glossary/term/encryption
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-82 Rev. 2, NIST SP 800-82r3)
  url: https://csrc.nist.gov/glossary/term/encryption
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-101 Rev. 1, NIST SP 800-72)
  url: https://csrc.nist.gov/glossary/term/encryption
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-133, NIST SP 800-133 Rev.1, NIST SP 800-57 Part 1 Rev.
    4, NIST SP 800-57 Part 2, NIST SP 800-57 Part 2 Rev.1, NIST SP 800-57 Part 1 Rev.
    5, NIST SP 800-133 Rev. 2, NIST SP 800-57 Part 1 Rev. 3)
  url: https://csrc.nist.gov/glossary/term/encryption
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-20, NIST SP 800-67 Rev. 2, NIST SP 800-67 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/encryption
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-38A)
  url: https://csrc.nist.gov/glossary/term/encryption
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-47)
  url: https://csrc.nist.gov/glossary/term/encryption
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56B Rev. 2, NIST SP 800-56B Rev. 1)
  url: https://csrc.nist.gov/glossary/term/encryption
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-175B Rev. 1)
  url: https://csrc.nist.gov/glossary/term/encryption
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 7621 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/encryption
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, cryptographic transformation of data (called "plaintext") into a form (called "cipher text") that conceals the data's original meaning to prevent it from being known or used. Per CISA, the process of converting plaintext into ciphertext using cryptographic techniques to prevent unauthorized access to sensitive information. Per NIST CSRC (NIST SP 800-175A), the process of transforming plaintext into ciphertext for the purpose of security or privacy. Per IETF RFC 4949, 1. (I) Cryptographic transformation of data (called "plain text") into a different form (called "cipher text") that conceals the data's original meaning and prevents the original form from being used. The corresponding reverse process is "decryption", a transformation that restores encrypted data to its original form. (See: cryptography.) 2. (O) "The cryptographic transformation of data to produce ciphertext." [I7498-2] Usage: For this concept, IDOCs SHOULD use the verb "to encrypt" (and related variations: encryption, decrypt, and decryption). However, because of cultural biases involving human burial, some international documents (particularly ISO and CCITT standards) avoid "to encrypt" and instead use the verb "to encipher" (and related variations: encipherment, decipher, decipherment). Tutorial: Usually, the plaintext input to an encryption operation is clear text. But in some cases, the plain text may be cipher text that was output from another encryption operation. (See: superencryption.) Encryption and decryption involve a mathematical algorithm for transforming data. Besides the data to be transformed, the algorithm has one or more inputs that are control parameters: (a) a key that varies the transformation and, in some cases, (b) an IV that establishes the starting state of the algorithm.

## Authoritative Sources
### SANS — SANS Glossary
> "Cryptographic transformation of data (called "plaintext") into a form (called "cipher text") that conceals the data's original meaning to prevent it from being known or used."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### CISA — CISA Glossary
> "The process of converting plaintext into ciphertext using cryptographic techniques to prevent unauthorized access to sensitive information."
> Link: https://www.cisa.gov/

### NIST CSRC — NIST CSRC (NIST SP 800-175A)
> "The process of transforming plaintext into ciphertext for the purpose of security or privacy."
> Link: https://csrc.nist.gov/glossary/term/encryption

### NIST CSRC — NIST CSRC (NIST IR 8459)
> "The process of transforming plaintext into ciphertext."
> Link: https://csrc.nist.gov/glossary/term/encryption

### NIST CSRC — NIST CSRC (NIST IR 8547)
> "The process of transforming plaintext into ciphertext using a cryptographic algorithm and key."
> Link: https://csrc.nist.gov/glossary/term/encryption

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022, NIST SP 800-12 Rev. 1, NIST SP 1800-21B)
> "The cryptographic transformation of data to produce ciphertext."
> Link: https://csrc.nist.gov/glossary/term/encryption

### NIST CSRC — NIST CSRC (NIST SP 800-82 Rev. 2, NIST SP 800-82r3)
> "Cryptographic transformation of data (called “plaintext”) into a form (called “ciphertext”) that conceals the data’s original meaning to prevent it from being known or used. If the transformation is reversible, the corresponding reversal process is called “decryption,” which is a transformation that restores encrypted data to its original state."
> Link: https://csrc.nist.gov/glossary/term/encryption

### NIST CSRC — NIST CSRC (NIST SP 800-101 Rev. 1, NIST SP 800-72)
> "Any procedure used in cryptography to convert plain text into cipher text to prevent anyone but the intended recipient from reading that data."
> Link: https://csrc.nist.gov/glossary/term/encryption

### NIST CSRC — NIST CSRC (NIST SP 800-133, NIST SP 800-133 Rev.1, NIST SP 800-57 Part 1 Rev. 4, NIST SP 800-57 Part 2, NIST SP 800-57 Part 2 Rev.1, NIST SP 800-57 Part 1 Rev. 5, NIST SP 800-133 Rev. 2, NIST SP 800-57 Part 1 Rev. 3)
> "The process of changing plaintext into ciphertext using a cryptographic algorithm and key."
> Link: https://csrc.nist.gov/glossary/term/encryption

### NIST CSRC — NIST CSRC (NIST SP 800-20, NIST SP 800-67 Rev. 2, NIST SP 800-67 Rev. 1)
> "The process of transforming plaintext into ciphertext."
> Link: https://csrc.nist.gov/glossary/term/encryption

### NIST CSRC — NIST CSRC (NIST SP 800-38A)
> "The process of a confidentiality mode that transforms usable data into an unreadable form."
> Link: https://csrc.nist.gov/glossary/term/encryption

### NIST CSRC — NIST CSRC (NIST SP 800-47)
> "The translation of data into a form that is unintelligible without a deciphering mechanism."
> Link: https://csrc.nist.gov/glossary/term/encryption

### NIST CSRC — NIST CSRC (NIST SP 800-56B Rev. 2, NIST SP 800-56B Rev. 1)
> "The process of transforming plaintext into ciphertext using a cryptographic algorithm and key."
> Link: https://csrc.nist.gov/glossary/term/encryption

### NIST CSRC — NIST CSRC (NIST SP 800-175B Rev. 1)
> "The process of changing plaintext into ciphertext using a cryptographic algorithm for the purpose of security or privacy."
> Link: https://csrc.nist.gov/glossary/term/encryption

### NIST CSRC — NIST CSRC (NISTIR 7621 Rev. 1)
> "The process of changing plaintext into ciphertext."
> Link: https://csrc.nist.gov/glossary/term/encryption

### IETF RFC 4949 — IETF RFC 4949
> "1. (I) Cryptographic transformation of data (called "plain text") into a different form (called "cipher text") that conceals the data's original meaning and prevents the original form from being used. The corresponding reverse process is "decryption", a transformation that restores encrypted data to its original form. (See: cryptography.) 2. (O) "The cryptographic transformation of data to produce ciphertext." [I7498-2] Usage: For this concept, IDOCs SHOULD use the verb "to encrypt" (and related variations: encryption, decrypt, and decryption). However, because of cultural biases involving human burial, some international documents (particularly ISO and CCITT standards) avoid "to encrypt" and instead use the verb "to encipher" (and related variations: encipherment, decipher, decipherment). Tutorial: Usually, the plaintext input to an encryption operation is clear text. But in some cases, the plain text may be cipher text that was output from another encryption operation. (See: superencryption.) Encryption and decryption involve a mathematical algorithm for transforming data. Besides the data to be transformed, the algorithm has one or more inputs that are control parameters: (a) a key that varies the transformation and, in some cases, (b) an IV that establishes the starting state of the algorithm."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [cryptography](cryptography.md)
- [superencryption](superencryption.md)
- [cryptographic](cryptographic.md)
- [transformation](transformation.md)
- [plaintext](plaintext.md)
- [cipher-text](cipher-text.md)
- [process](process.md)
- [ciphertext](ciphertext.md)
