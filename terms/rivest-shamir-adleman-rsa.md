---
term: Rivest-Shamir-Adleman (RSA)
slug: rivest-shamir-adleman-rsa
manual_locked: false
summary: 'Per IETF RFC 4949 (Normative / Defined term), an algorithm for asymmetric
  cryptography, invented in 1977 by Ron Rivest, Adi Shamir, and Leonard Adleman [RSA78].
  Tutorial: RSA uses exponentiation modulo the product of two large prime numbers.
  The difficulty of breaking RSA is believed to be equivalent to the difficulty of
  factoring integers that are the product of two large prime numbers of approximately
  equal size. To create an RSA key pair, randomly choose two large prime numbers,
  p and q, and compute the modulus, n = pq. Randomly choose a number e, the public
  exponent, that is less than n and relatively prime to (p-1)(q-1). Choose another
  number d, the private exponent, such that ed-1 evenly divides (p-1)(q-1). The public
  key is the set of numbers (n,e), and the private key is the set (n,d). It is assumed
  to be difficult to compute the private key (n,d) from the public key (n,e). However,
  if n can be factored into p and q, then the private key d can be computed easily.
  Thus, RSA security depends on the assumption that it is computationally difficult
  to factor a number that is the product of two large prime numbers. (Of course, p
  and q are treated as part of the private key, or else are destroyed after computing
  n.) For encryption of a message, m, to be sent to Bob, Alice uses Bob''s public
  key (n,e) to compute m**e (mod n) = c. She sends c to Bob. Bob computes c**d (mod
  n) = m. Only Bob knows d, so only Bob can compute c**d (mod n) to recover m. To
  provide data origin authentication of a message, m, to be sent to Bob, Alice computes
  m**d (mod n) = s, where (d,n) is Alice''s private key. She sends m and s to Bob.
  To recover the message that only Alice could have sent, Bob computes s**e (mod n)
  = m, where (e,n) is Alice''s public key. To ensure data integrity in addition to
  data origin authentication requires extra computation steps in which Alice and Bob
  use a cryptographic hash function h (see: digital signature). Alice computes the
  hash value h(m) = v, and then encrypts v with her private key to get s. She sends
  m and s. Bob receives m'' and s'', either of which might have been changed from
  the m and s that Alice sent. To test this, he decrypts s'' with Alice''s public
  key to get v''. He then computes h(m'') = v". If v'' equals v", Bob is assured that
  m'' is the same m that Alice sent.'
aliases:
- Rivest-Shamir-Adleman
- RSA
related_terms:
- digital-signature
- algorithm
- asymmetric-cryptography
- product
- key-pair
- modulus
- public
- relatively-prime
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Normative / Defined term), an algorithm for asymmetric cryptography, invented in 1977 by Ron Rivest, Adi Shamir, and Leonard Adleman [RSA78]. Tutorial: RSA uses exponentiation modulo the product of two large prime numbers. The difficulty of breaking RSA is believed to be equivalent to the difficulty of factoring integers that are the product of two large prime numbers of approximately equal size. To create an RSA key pair, randomly choose two large prime numbers, p and q, and compute the modulus, n = pq. Randomly choose a number e, the public exponent, that is less than n and relatively prime to (p-1)(q-1). Choose another number d, the private exponent, such that ed-1 evenly divides (p-1)(q-1). The public key is the set of numbers (n,e), and the private key is the set (n,d). It is assumed to be difficult to compute the private key (n,d) from the public key (n,e). However, if n can be factored into p and q, then the private key d can be computed easily. Thus, RSA security depends on the assumption that it is computationally difficult to factor a number that is the product of two large prime numbers. (Of course, p and q are treated as part of the private key, or else are destroyed after computing n.) For encryption of a message, m, to be sent to Bob, Alice uses Bob's public key (n,e) to compute m**e (mod n) = c. She sends c to Bob. Bob computes c**d (mod n) = m. Only Bob knows d, so only Bob can compute c**d (mod n) to recover m. To provide data origin authentication of a message, m, to be sent to Bob, Alice computes m**d (mod n) = s, where (d,n) is Alice's private key. She sends m and s to Bob. To recover the message that only Alice could have sent, Bob computes s**e (mod n) = m, where (e,n) is Alice's public key. To ensure data integrity in addition to data origin authentication requires extra computation steps in which Alice and Bob use a cryptographic hash function h (see: digital signature). Alice computes the hash value h(m) = v, and then encrypts v with her private key to get s. She sends m and s. Bob receives m' and s', either of which might have been changed from the m and s that Alice sent. To test this, he decrypts s' with Alice's public key to get v'. He then computes h(m') = v". If v' equals v", Bob is assured that m' is the same m that Alice sent.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "An algorithm for asymmetric cryptography, invented in 1977 by Ron Rivest, Adi Shamir, and Leonard Adleman [RSA78]. Tutorial: RSA uses exponentiation modulo the product of two large prime numbers. The difficulty of breaking RSA is believed to be equivalent to the difficulty of factoring integers that are the product of two large prime numbers of approximately equal size. To create an RSA key pair, randomly choose two large prime numbers, p and q, and compute the modulus, n = pq. Randomly choose a number e, the public exponent, that is less than n and relatively prime to (p-1)(q-1). Choose another number d, the private exponent, such that ed-1 evenly divides (p-1)(q-1). The public key is the set of numbers (n,e), and the private key is the set (n,d). It is assumed to be difficult to compute the private key (n,d) from the public key (n,e). However, if n can be factored into p and q, then the private key d can be computed easily. Thus, RSA security depends on the assumption that it is computationally difficult to factor a number that is the product of two large prime numbers. (Of course, p and q are treated as part of the private key, or else are destroyed after computing n.) For encryption of a message, m, to be sent to Bob, Alice uses Bob's public key (n,e) to compute m**e (mod n) = c. She sends c to Bob. Bob computes c**d (mod n) = m. Only Bob knows d, so only Bob can compute c**d (mod n) to recover m. To provide data origin authentication of a message, m, to be sent to Bob, Alice computes m**d (mod n) = s, where (d,n) is Alice's private key. She sends m and s to Bob. To recover the message that only Alice could have sent, Bob computes s**e (mod n) = m, where (e,n) is Alice's public key. To ensure data integrity in addition to data origin authentication requires extra computation steps in which Alice and Bob use a cryptographic hash function h (see: digital signature). Alice computes the hash value h(m) = v, and then encrypts v with her private key to get s. She sends m and s. Bob receives m' and s', either of which might have been changed from the m and s that Alice sent. To test this, he decrypts s' with Alice's public key to get v'. He then computes h(m') = v". If v' equals v", Bob is assured that m' is the same m that Alice sent."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [digital-signature](digital-signature.md)
- [algorithm](algorithm.md)
- [asymmetric-cryptography](asymmetric-cryptography.md)
- [product](product.md)
- [key-pair](key-pair.md)
- [modulus](modulus.md)
- [public](public.md)
- [relatively-prime](relatively-prime.md)
