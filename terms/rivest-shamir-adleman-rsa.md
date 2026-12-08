---
term: Rivest-Shamir-Adleman (RSA)
slug: rivest-shamir-adleman-rsa
manual_locked: false
summary: 'Per SANS, an algorithm for asymmetric cryptography, invented in 1977 by
  Ron Rivest, Adi Shamir, and Leonard Adleman. Per NIST CSRC (NIST SP 800-15), for
  the purposes of this specification, RSA is a public-key signature algorithm specified
  by PKCS #1. As a reversible public-key algorithm, it may also be used for encryption.
  Per IETF RFC 4949 (Normative / Defined term), an algorithm for asymmetric cryptography,
  invented in 1977 by Ron Rivest, Adi Shamir, and Leonard Adleman [RSA78]. Tutorial:
  RSA uses exponentiation modulo the product of two large prime numbers. The difficulty
  of breaking RSA is believed to be equivalent to the difficulty of factoring integers
  that are the product of two large prime numbers of approximately equal size. To
  create an RSA key pair, randomly choose two large prime numbers, p and q, and compute
  the modulus, n = pq. Randomly choose a number e, the public exponent, that is less
  than n and relatively prime to (p-1)(q-1). Choose another number d, the private
  exponent, such that ed-1 evenly divides (p-1)(q-1). The public key is the set of
  numbers (n,e), and the private key is the set (n,d). It is assumed to be difficult
  to compute the private key (n,d) from the public key (n,e). However, if n can be
  factored into p and q, then the private key d can be computed easily. Thus, RSA
  security depends on the assumption that it is computationally difficult to factor
  a number that is the product of two large prime numbers. (Of course, p and q are
  treated as part of the private key, or else are destroyed after computing n.) For
  encryption of a message, m, to be sent to Bob, Alice uses Bob''s public key (n,e)
  to compute m**e (mod n) = c. She sends c to Bob. Bob computes c**d (mod n) = m.
  Only Bob knows d, so only Bob can compute c**d (mod n) to recover m. To provide
  data origin authentication of a message, m, to be sent to Bob, Alice computes m**d
  (mod n) = s, where (d,n) is Alice''s private key. She sends m and s to Bob. To recover
  the message that only Alice could have sent, Bob computes s**e (mod n) = m, where
  (e,n) is Alice''s public key. To ensure data integrity in addition to data origin
  authentication requires extra computation steps in which Alice and Bob use a cryptographic
  hash function h (see: digital signature). Alice computes the hash value h(m) = v,
  and then encrypts v with her private key to get s. She sends m and s. Bob receives
  m'' and s'', either of which might have been changed from the m and s that Alice
  sent. To test this, he decrypts s'' with Alice''s public key to get v''. He then
  computes h(m'') = v". If v'' equals v", Bob is assured that m'' is the same m that
  Alice sent.'
aliases:
- Rivest-Shamir-Adleman
- RSA
related_terms:
- digital-signature
- algorithm
- asymmetric-cryptography
- specification
- public
- signature
- encryption
- product
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-15)
  url: https://csrc.nist.gov/glossary/term/rivest_shamir_adleman
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/rivest_shamir_adleman
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-89)
  url: https://csrc.nist.gov/glossary/term/rivest_shamir_adleman
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-175B Rev. 1)
  url: https://csrc.nist.gov/glossary/term/rivest_shamir_adleman
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16C, NIST SP 1800-16D)
  url: https://csrc.nist.gov/glossary/term/rivest_shamir_adleman
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, an algorithm for asymmetric cryptography, invented in 1977 by Ron Rivest, Adi Shamir, and Leonard Adleman. Per NIST CSRC (NIST SP 800-15), for the purposes of this specification, RSA is a public-key signature algorithm specified by PKCS #1. As a reversible public-key algorithm, it may also be used for encryption. Per IETF RFC 4949 (Normative / Defined term), an algorithm for asymmetric cryptography, invented in 1977 by Ron Rivest, Adi Shamir, and Leonard Adleman [RSA78]. Tutorial: RSA uses exponentiation modulo the product of two large prime numbers. The difficulty of breaking RSA is believed to be equivalent to the difficulty of factoring integers that are the product of two large prime numbers of approximately equal size. To create an RSA key pair, randomly choose two large prime numbers, p and q, and compute the modulus, n = pq. Randomly choose a number e, the public exponent, that is less than n and relatively prime to (p-1)(q-1). Choose another number d, the private exponent, such that ed-1 evenly divides (p-1)(q-1). The public key is the set of numbers (n,e), and the private key is the set (n,d). It is assumed to be difficult to compute the private key (n,d) from the public key (n,e). However, if n can be factored into p and q, then the private key d can be computed easily. Thus, RSA security depends on the assumption that it is computationally difficult to factor a number that is the product of two large prime numbers. (Of course, p and q are treated as part of the private key, or else are destroyed after computing n.) For encryption of a message, m, to be sent to Bob, Alice uses Bob's public key (n,e) to compute m**e (mod n) = c. She sends c to Bob. Bob computes c**d (mod n) = m. Only Bob knows d, so only Bob can compute c**d (mod n) to recover m. To provide data origin authentication of a message, m, to be sent to Bob, Alice computes m**d (mod n) = s, where (d,n) is Alice's private key. She sends m and s to Bob. To recover the message that only Alice could have sent, Bob computes s**e (mod n) = m, where (e,n) is Alice's public key. To ensure data integrity in addition to data origin authentication requires extra computation steps in which Alice and Bob use a cryptographic hash function h (see: digital signature). Alice computes the hash value h(m) = v, and then encrypts v with her private key to get s. She sends m and s. Bob receives m' and s', either of which might have been changed from the m and s that Alice sent. To test this, he decrypts s' with Alice's public key to get v'. He then computes h(m') = v". If v' equals v", Bob is assured that m' is the same m that Alice sent.

## Authoritative Sources
### SANS — SANS Glossary
> "An algorithm for asymmetric cryptography, invented in 1977 by Ron Rivest, Adi Shamir, and Leonard Adleman."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### NIST CSRC — NIST CSRC (NIST SP 800-15)
> "For the purposes of this specification, RSA is a public-key signature algorithm specified by PKCS #1. As a reversible public-key algorithm, it may also be used for encryption."
> Link: https://csrc.nist.gov/glossary/term/rivest_shamir_adleman

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
> "Rivest, Shamir, Adelman; an algorithm approved in [FIPS 186] for digital signatures and in [SP 800-56B] for key establishment."
> Link: https://csrc.nist.gov/glossary/term/rivest_shamir_adleman

### NIST CSRC — NIST CSRC (NIST SP 800-89)
> "Algorithm developed by Rivest, Shamir and Adelman (allowed in FIPS 186-3 and specified in ANS X9.31 and PKCS #1)."
> Link: https://csrc.nist.gov/glossary/term/rivest_shamir_adleman

### NIST CSRC — NIST CSRC (NIST SP 800-175B Rev. 1)
> "A public-key algorithm that is used for key establishment and the generation and verification of digital signatures."
> Link: https://csrc.nist.gov/glossary/term/rivest_shamir_adleman

### NIST CSRC — NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16C, NIST SP 1800-16D)
> "An algorithm approved in FIPS 186 for digital signatures and in SP 800-56B for key establishment."
> Link: https://csrc.nist.gov/glossary/term/rivest_shamir_adleman

### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "An algorithm for asymmetric cryptography, invented in 1977 by Ron Rivest, Adi Shamir, and Leonard Adleman [RSA78]. Tutorial: RSA uses exponentiation modulo the product of two large prime numbers. The difficulty of breaking RSA is believed to be equivalent to the difficulty of factoring integers that are the product of two large prime numbers of approximately equal size. To create an RSA key pair, randomly choose two large prime numbers, p and q, and compute the modulus, n = pq. Randomly choose a number e, the public exponent, that is less than n and relatively prime to (p-1)(q-1). Choose another number d, the private exponent, such that ed-1 evenly divides (p-1)(q-1). The public key is the set of numbers (n,e), and the private key is the set (n,d). It is assumed to be difficult to compute the private key (n,d) from the public key (n,e). However, if n can be factored into p and q, then the private key d can be computed easily. Thus, RSA security depends on the assumption that it is computationally difficult to factor a number that is the product of two large prime numbers. (Of course, p and q are treated as part of the private key, or else are destroyed after computing n.) For encryption of a message, m, to be sent to Bob, Alice uses Bob's public key (n,e) to compute m**e (mod n) = c. She sends c to Bob. Bob computes c**d (mod n) = m. Only Bob knows d, so only Bob can compute c**d (mod n) to recover m. To provide data origin authentication of a message, m, to be sent to Bob, Alice computes m**d (mod n) = s, where (d,n) is Alice's private key. She sends m and s to Bob. To recover the message that only Alice could have sent, Bob computes s**e (mod n) = m, where (e,n) is Alice's public key. To ensure data integrity in addition to data origin authentication requires extra computation steps in which Alice and Bob use a cryptographic hash function h (see: digital signature). Alice computes the hash value h(m) = v, and then encrypts v with her private key to get s. She sends m and s. Bob receives m' and s', either of which might have been changed from the m and s that Alice sent. To test this, he decrypts s' with Alice's public key to get v'. He then computes h(m') = v". If v' equals v", Bob is assured that m' is the same m that Alice sent."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "See: Rivest-Shamir-Adleman."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [digital-signature](digital-signature.md)
- [algorithm](algorithm.md)
- [asymmetric-cryptography](asymmetric-cryptography.md)
- [specification](specification.md)
- [public](public.md)
- [signature](signature.md)
- [encryption](encryption.md)
- [product](product.md)
