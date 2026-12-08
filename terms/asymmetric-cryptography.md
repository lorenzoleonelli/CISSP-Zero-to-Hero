---
term: Asymmetric Cryptography
slug: asymmetric-cryptography
manual_locked: false
summary: 'Per SANS, public-key cryptography; A modern branch of cryptography in which
  the algorithms employ a pair of keys (a public key and a private key) and use a
  different component of the pair for different steps of the algorithm. Per CISA,
  asymmetric encryption (public-key cryptography) uses a pair of keys - a public key
  for encryption and a private key for decryption - to secure data exchange, enabling
  confidential communication without pre-sharing keys. Per NIST CSRC (FIPS 204), cryptography
  that uses two separate keys to exchange data — one to encrypt or digitally sign
  the data and one to decrypt the data or verify the digital signature. Also known
  as public-key cryptography. Per IETF RFC 4949 (Informational / Cross-reference),
  a modern branch of cryptography (popularly known as "public- key cryptography")
  in which the algorithms use a pair of keys (a public key and a private key) and
  use a different component of the pair for each of two counterpart cryptographic
  operations (e.g., encryption and decryption, or signature creation and signature
  verification). (See: key pair, symmetric cryptography.) Tutorial: Asymmetric algorithms
  have key management advantages over equivalently strong symmetric ones. First, one
  key of the pair need not be known by anyone but its owner; so it can more easily
  be kept secret. Second, although the other key is shared by all entities that use
  the algorithm, that key need not be kept secret from other, non-using entities;
  thus, the key-distribution part of key management can be done more easily. Asymmetric
  cryptography can be used to create algorithms for encryption, digital signature,
  and key agreement: - In an asymmetric encryption algorithm (e.g., "RSA"), when Alice
  wants to ensure confidentiality for data she sends to Bob, she encrypts the data
  with a public key provided by Bob. Only Bob has the matching private key that is
  needed to decrypt the data. (Compare: seal.) - In an asymmetric digital signature
  algorithm (e.g., "DSA"), when Alice wants to ensure data integrity or provide authentication
  for data she sends to Bob, she uses her private key to sign the data (i.e., create
  a digital signature based on the data). To verify the signature, Bob uses the matching
  public key that Alice has provided. - In an asymmetric key-agreement algorithm (e.g.,
  "Diffie- Hellman-Merkle"), Alice and Bob each send their own public key to the other
  party. Then each uses their own private key and the other''s public key to compute
  the new key value.'
aliases: []
related_terms:
- key-pair
- symmetric-cryptography
- seal
- public
- cryptography
- public-key
- private-key
- fckms-component-component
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
  ref: NIST CSRC (FIPS 204)
  url: https://csrc.nist.gov/glossary/term/asymmetric_cryptography
- name: NIST CSRC
  ref: NIST CSRC (NIST IR 8547)
  url: https://csrc.nist.gov/glossary/term/asymmetric_cryptography
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
  url: https://csrc.nist.gov/glossary/term/asymmetric_cryptography
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015)
  url: https://csrc.nist.gov/glossary/term/asymmetric_cryptography
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77)
  url: https://csrc.nist.gov/glossary/term/asymmetric_cryptography
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/asymmetric_cryptography
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, public-key cryptography; A modern branch of cryptography in which the algorithms employ a pair of keys (a public key and a private key) and use a different component of the pair for different steps of the algorithm. Per CISA, asymmetric encryption (public-key cryptography) uses a pair of keys - a public key for encryption and a private key for decryption - to secure data exchange, enabling confidential communication without pre-sharing keys. Per NIST CSRC (FIPS 204), cryptography that uses two separate keys to exchange data — one to encrypt or digitally sign the data and one to decrypt the data or verify the digital signature. Also known as public-key cryptography. Per IETF RFC 4949 (Informational / Cross-reference), a modern branch of cryptography (popularly known as "public- key cryptography") in which the algorithms use a pair of keys (a public key and a private key) and use a different component of the pair for each of two counterpart cryptographic operations (e.g., encryption and decryption, or signature creation and signature verification). (See: key pair, symmetric cryptography.) Tutorial: Asymmetric algorithms have key management advantages over equivalently strong symmetric ones. First, one key of the pair need not be known by anyone but its owner; so it can more easily be kept secret. Second, although the other key is shared by all entities that use the algorithm, that key need not be kept secret from other, non-using entities; thus, the key-distribution part of key management can be done more easily. Asymmetric cryptography can be used to create algorithms for encryption, digital signature, and key agreement: - In an asymmetric encryption algorithm (e.g., "RSA"), when Alice wants to ensure confidentiality for data she sends to Bob, she encrypts the data with a public key provided by Bob. Only Bob has the matching private key that is needed to decrypt the data. (Compare: seal.) - In an asymmetric digital signature algorithm (e.g., "DSA"), when Alice wants to ensure data integrity or provide authentication for data she sends to Bob, she uses her private key to sign the data (i.e., create a digital signature based on the data). To verify the signature, Bob uses the matching public key that Alice has provided. - In an asymmetric key-agreement algorithm (e.g., "Diffie- Hellman-Merkle"), Alice and Bob each send their own public key to the other party. Then each uses their own private key and the other's public key to compute the new key value.

## Authoritative Sources
### SANS — SANS Glossary
> "Public-key cryptography; A modern branch of cryptography in which the algorithms employ a pair of keys (a public key and a private key) and use a different component of the pair for different steps of the algorithm."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### CISA — CISA Glossary
> "Asymmetric encryption (public-key cryptography) uses a pair of keys - a public key for encryption and a private key for decryption - to secure data exchange, enabling confidential communication without pre-sharing keys"
> Link: https://www.cisa.gov/

### NIST CSRC — NIST CSRC (FIPS 204)
> "Cryptography that uses two separate keys to exchange data — one to encrypt or digitally sign the data and one to decrypt the data or verify the digital signature. Also known as public-key cryptography."
> Link: https://csrc.nist.gov/glossary/term/asymmetric_cryptography

### NIST CSRC — NIST CSRC (NIST IR 8547)
> "Cryptography that uses two separate keys to exchange data — one to encrypt or digitally sign the data and one to decrypt the data or verify the digital signature. Also known as public-key cryptography."
> Link: https://csrc.nist.gov/glossary/term/asymmetric_cryptography

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
> "Encryption system that uses a public-private key pair for encryption and/or digital signature."
> Link: https://csrc.nist.gov/glossary/term/asymmetric_cryptography

### NIST CSRC — NIST CSRC (CNSSI 4009-2015)
> "See public key cryptography (PKC)."
> Link: https://csrc.nist.gov/glossary/term/asymmetric_cryptography

### NIST CSRC — NIST CSRC (NIST SP 800-77)
> "Cryptography that uses separate keys for encryption and decryption; also known as public key cryptography."
> Link: https://csrc.nist.gov/glossary/term/asymmetric_cryptography

### NIST CSRC — NIST CSRC (NIST SP 800-77 Rev. 1)
> "Cryptography that uses two separate keys to exchange data, one to encrypt or digitally sign the data and one for decrypting the data or verifying the digital signature. Also known as public key cryptography."
> Link: https://csrc.nist.gov/glossary/term/asymmetric_cryptography

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A modern branch of cryptography (popularly known as "public- key cryptography") in which the algorithms use a pair of keys (a public key and a private key) and use a different component of the pair for each of two counterpart cryptographic operations (e.g., encryption and decryption, or signature creation and signature verification). (See: key pair, symmetric cryptography.) Tutorial: Asymmetric algorithms have key management advantages over equivalently strong symmetric ones. First, one key of the pair need not be known by anyone but its owner; so it can more easily be kept secret. Second, although the other key is shared by all entities that use the algorithm, that key need not be kept secret from other, non-using entities; thus, the key-distribution part of key management can be done more easily. Asymmetric cryptography can be used to create algorithms for encryption, digital signature, and key agreement: - In an asymmetric encryption algorithm (e.g., "RSA"), when Alice wants to ensure confidentiality for data she sends to Bob, she encrypts the data with a public key provided by Bob. Only Bob has the matching private key that is needed to decrypt the data. (Compare: seal.) - In an asymmetric digital signature algorithm (e.g., "DSA"), when Alice wants to ensure data integrity or provide authentication for data she sends to Bob, she uses her private key to sign the data (i.e., create a digital signature based on the data). To verify the signature, Bob uses the matching public key that Alice has provided. - In an asymmetric key-agreement algorithm (e.g., "Diffie- Hellman-Merkle"), Alice and Bob each send their own public key to the other party. Then each uses their own private key and the other's public key to compute the new key value."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [key-pair](key-pair.md)
- [symmetric-cryptography](symmetric-cryptography.md)
- [seal](seal.md)
- [public](public.md)
- [cryptography](cryptography.md)
- [public-key](public-key.md)
- [private-key](private-key.md)
- [fckms-component-component](fckms-component-component.md)
