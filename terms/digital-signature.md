---
term: Digital Signature
slug: digital-signature
manual_locked: false
summary: 'Per SANS, a digital signature is a hash of a message that uniquely identifies
  the sender of the message and proves the message hasn''t changed since transmission.
  Per CISA, a value computed with a cryptographic process using a private key and
  then appended to a data object, thereby digitally signing the data. Per NIST CSRC
  (FIPS 186-5), the result of a cryptographic transformation of data that, when properly
  implemented, provides a mechanism for verifying origin authentication, data integrity,
  and signatory non-repudiation. Per IETF RFC 4949, 1. (I) A value computed with a
  cryptographic algorithm and associated with a data object in such a way that any
  recipient of the data can use the signature to verify the data''s origin and integrity.
  (See: data origin authentication service, data integrity service, signer. Compare:
  digitized signature, electronic signature.) 2. (O) "Data appended to, or a cryptographic
  transformation of, a data unit that allows a recipient of the data unit to prove
  the source and integrity of the data unit and protect against forgery, e.g. by the
  recipient." [I7498-2] Tutorial: A digital signature should have these properties:
  - Be capable of being verified. (See: validate vs. verify.) - Be bound to the signed
  data object in such a way that if the data is changed, then when an attempt is made
  to verify the signature, it will be seen as not authentic. (In some schemes, the
  signature is appended to the signed object as stated by definition 2, but in other
  it, schemes is not.) - Uniquely identify a system entity as being the signer. -
  Be under the signer''s sole control, so that it cannot be created by any other entity.
  To achieve these properties, the data object is first input to a hash function,
  and then the hash result is cryptographically transformed using a private key of
  the signer. The final resulting value is called the digital signature of the data
  object. The signature value is a protected checksum, because the properties of a
  cryptographic hash ensure that if the data object is changed, the digital signature
  will no longer match it. The digital signature is unforgeable because one cannot
  be certain of correctly creating or changing the signature without knowing the private
  key of the supposed signer. Some digital signature schemes use an asymmetric encryption
  algorithm (e.g., "RSA") to transform the hash result. Thus, when Alice needs to
  sign a message to send to Bob, she can use her private key to encrypt the hash result.
  Bob receives both the message and the digital signature. Bob can use Alice''s public
  key to decrypt the signature, and then compare the plaintext result to the hash
  result that he computes by hashing the message himself. If the values are equal,
  Bob accepts the message because he is certain that it is from Alice and has arrived
  unchanged. If the values are not equal, Bob rejects the message because either the
  message or the signature was altered in transit. Other digital signature schemes
  (e.g., "DSS") transform the hash result with an algorithm (e.g., "DSA", "El Gamal")
  that cannot be directly used to encrypt data. Such a scheme creates a signature
  value from the hash and provides a way to verify the signature value, but does not
  provide a way to recover the hash result from the signature value. In some countries,
  such a scheme may improve exportability and avoid other legal constraints on usage.
  Alice sends the signature value to Bob along with both the message and its hash
  result. The algorithm enables Bob to use Alice''s public signature key and the signature
  value to verify the hash result he receives. Then, as before, he compares that hash
  result she sent to the one that he computes by hashing the message himself.'
aliases: []
related_terms:
- data-origin-authentication-service
- data-integrity-service
- signer
- digitized-signature
- electronic-signature-e-signature
- message
- sender
- transmission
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
  ref: NIST CSRC (FIPS 186-5)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (FIPS 204, NIST IR 8547)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (FIPS 205)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-12 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3, NISTIR 8011 Vol. 3)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-102, NIST SP 800-133)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-106)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-107 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-15)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-152)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-32)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 2)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-89)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-133 Rev.1)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-175B Rev. 1)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 5)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-133 Rev. 2)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16C, NIST SP 1800-16D)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 7316)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 8202)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 3)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/digital_signature
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, a digital signature is a hash of a message that uniquely identifies the sender of the message and proves the message hasn't changed since transmission. Per CISA, a value computed with a cryptographic process using a private key and then appended to a data object, thereby digitally signing the data. Per NIST CSRC (FIPS 186-5), the result of a cryptographic transformation of data that, when properly implemented, provides a mechanism for verifying origin authentication, data integrity, and signatory non-repudiation. Per IETF RFC 4949, 1. (I) A value computed with a cryptographic algorithm and associated with a data object in such a way that any recipient of the data can use the signature to verify the data's origin and integrity. (See: data origin authentication service, data integrity service, signer. Compare: digitized signature, electronic signature.) 2. (O) "Data appended to, or a cryptographic transformation of, a data unit that allows a recipient of the data unit to prove the source and integrity of the data unit and protect against forgery, e.g. by the recipient." [I7498-2] Tutorial: A digital signature should have these properties: - Be capable of being verified. (See: validate vs. verify.) - Be bound to the signed data object in such a way that if the data is changed, then when an attempt is made to verify the signature, it will be seen as not authentic. (In some schemes, the signature is appended to the signed object as stated by definition 2, but in other it, schemes is not.) - Uniquely identify a system entity as being the signer. - Be under the signer's sole control, so that it cannot be created by any other entity. To achieve these properties, the data object is first input to a hash function, and then the hash result is cryptographically transformed using a private key of the signer. The final resulting value is called the digital signature of the data object. The signature value is a protected checksum, because the properties of a cryptographic hash ensure that if the data object is changed, the digital signature will no longer match it. The digital signature is unforgeable because one cannot be certain of correctly creating or changing the signature without knowing the private key of the supposed signer. Some digital signature schemes use an asymmetric encryption algorithm (e.g., "RSA") to transform the hash result. Thus, when Alice needs to sign a message to send to Bob, she can use her private key to encrypt the hash result. Bob receives both the message and the digital signature. Bob can use Alice's public key to decrypt the signature, and then compare the plaintext result to the hash result that he computes by hashing the message himself. If the values are equal, Bob accepts the message because he is certain that it is from Alice and has arrived unchanged. If the values are not equal, Bob rejects the message because either the message or the signature was altered in transit. Other digital signature schemes (e.g., "DSS") transform the hash result with an algorithm (e.g., "DSA", "El Gamal") that cannot be directly used to encrypt data. Such a scheme creates a signature value from the hash and provides a way to verify the signature value, but does not provide a way to recover the hash result from the signature value. In some countries, such a scheme may improve exportability and avoid other legal constraints on usage. Alice sends the signature value to Bob along with both the message and its hash result. The algorithm enables Bob to use Alice's public signature key and the signature value to verify the hash result he receives. Then, as before, he compares that hash result she sent to the one that he computes by hashing the message himself.

## Authoritative Sources
### SANS — SANS Glossary
> "A digital signature is a hash of a message that uniquely identifies the sender of the message and proves the message hasn't changed since transmission."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### CISA — CISA Glossary
> "A value computed with a cryptographic process using a private key and then appended to a data object, thereby digitally signing the data."
> Link: https://www.cisa.gov/

### NIST CSRC — NIST CSRC (FIPS 186-5)
> "The result of a cryptographic transformation of data that, when properly implemented, provides a mechanism for verifying origin authentication, data integrity, and signatory non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (FIPS 204, NIST IR 8547)
> "The result of a cryptographic transformation of data that, when properly implemented, provides a mechanism to verify origin authenticity and data integrity and to enforce signatory non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (FIPS 205)
> "The result of a cryptographic transformation of data that, when properly implemented, provides a mechanism for verifying origin authentication, data integrity, and signatory non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4)
> "An asymmetric key operation in which the private key is used to digitally sign data, and the public key is used to verify the signature. Digital signatures provide authenticity protection, integrity protection, and non-repudiation support but not confidentiality or replay attack protection."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-12 Rev. 1)
> "The result of a cryptographic transformation of data which, when properly implemented, provides the services of: 1. origin authentication, 2. data integrity, and 3. signer non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (CNSSI 4009-2015)
> "The result of a cryptographic transformation of data that, when properly implemented, provides the services of: 1. origin authentication, 2. data integrity, and 3. signer non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-63-3, NISTIR 8011 Vol. 3)
> "An asymmetric key operation where the private key is used to digitally sign data and the public key is used to verify the signature. Digital signatures provide authenticity protection, integrity protection, and non-repudiation, but not confidentiality protection."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-102, NIST SP 800-133)
> "The result of a cryptographic transformation of data that, when properly implemented, provides origin authentication, assurance of data integrity and signatory non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-106)
> "The output that results from the successful completion of a digital signature algorithm operating on data (e.g., a message) that is to be signed. When used appropriately, a digital signature can provide assurance of data integrity, origin authentication, and signatory non-repudiation. See [FIPS 186-3] for details."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-107 Rev. 1)
> "The result of applying two cryptographic functions (a hash function, followed by a digital signature function; see FIPS 186-3 for details). When the functions are properly implemented, the digital signature provides origin authentication, data integrity protection and signatory non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-15)
> "a data unit that allows a recipient of a message to verify the identity of the signatory and integrity of the message."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-152)
> "The result of a cryptographic transformation of data that, when properly implemented with a supporting infrastructure and policy, provides the services of: 1. Origin authentication, 2. Data integrity, and 3. Signer non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-32)
> "The result of a transformation of a message by means of a cryptographic system using keys such that a Relying Party can determine: (1) whether the transformation was created using the private key that corresponds to the public key in the signer’s digital certificate; and (2) whether the message has been altered since the transformation was made."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 2)
> "The result of a cryptographic transformation of data that, when
properly implemented, provides the services of:
1. origin authentication
2. data integrity, and
3. signer non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-89)
> "The result of a cryptographic transformation of data that, when properly implemented, provides origin authentication, data integrity and signatory non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
> "The result of a cryptographic transformation of data that, when properly implemented, provides the services of: 1. Source/entity authentication, 2. Data integrity authentication, and/or 3. Support for signer non-redudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-133 Rev.1)
> "The result of a cryptographic transformation of data that, when properly implemented, provides origin authentication, assurance of data integrity and supports signatory nonrepudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
> "The result of a cryptographic transformation of data that, when properly implemented with a supporting infrastructure and policy, provides the services of: 1. Origin (i.e., source) authentication, 2. Data integrity authentication, and 3. Support for signer non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-175B Rev. 1)
> "The result of a cryptographic transformation of data that, when properly implemented, provides the services of 1. Source authentication, 2. Data integrity, and 3. Support for signer non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 5)
> "The result of a cryptographic transformation of data that, when properly implemented with a supporting infrastructure and policy, provides the services of: 1. Source/identity authentication, 2. Data integrity authentication, and/or 3. Support for signer non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-133 Rev. 2)
> "The result of a cryptographic transformation of data that, when properly implemented, provides source authentication, assurance of data integrity, and supports signatory non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16C, NIST SP 1800-16D)
> "The result of a cryptographic transformation of data that, when properly implemented, provides origin authentication, assurance of data integrity, and signatory non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NISTIR 7316)
> "The result of a cryptographic transformation of data that, when properly implemented, provides the services of origin authentication, data integrity, and signer nonrepudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NISTIR 8202)
> "A cryptographic technique that utilizes asymmetric-keys to determine authenticity (i.e., users can verify that the message was signed with a private key corresponding to the specified public key), non-repudiation (a user cannot deny having sent a message) and integrity (that the message was not altered during transmission)."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 3)
> "The result of a cryptographic transformation of data that, when properly implemented with a supporting infrastructure and policy, provides the services of: 1. Origin authentication, 2. Data integrity, and 3. Signer non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> "An asymmetric key operation where the private key is used to digitally sign data and the public key is used to verify the signature. Digital signatures provide authenticity protection, integrity protection, and non-repudiation."
> Link: https://csrc.nist.gov/glossary/term/digital_signature

### IETF RFC 4949 — IETF RFC 4949
> "1. (I) A value computed with a cryptographic algorithm and associated with a data object in such a way that any recipient of the data can use the signature to verify the data's origin and integrity. (See: data origin authentication service, data integrity service, signer. Compare: digitized signature, electronic signature.) 2. (O) "Data appended to, or a cryptographic transformation of, a data unit that allows a recipient of the data unit to prove the source and integrity of the data unit and protect against forgery, e.g. by the recipient." [I7498-2] Tutorial: A digital signature should have these properties: - Be capable of being verified. (See: validate vs. verify.) - Be bound to the signed data object in such a way that if the data is changed, then when an attempt is made to verify the signature, it will be seen as not authentic. (In some schemes, the signature is appended to the signed object as stated by definition 2, but in other it, schemes is not.) - Uniquely identify a system entity as being the signer. - Be under the signer's sole control, so that it cannot be created by any other entity. To achieve these properties, the data object is first input to a hash function, and then the hash result is cryptographically transformed using a private key of the signer. The final resulting value is called the digital signature of the data object. The signature value is a protected checksum, because the properties of a cryptographic hash ensure that if the data object is changed, the digital signature will no longer match it. The digital signature is unforgeable because one cannot be certain of correctly creating or changing the signature without knowing the private key of the supposed signer. Some digital signature schemes use an asymmetric encryption algorithm (e.g., "RSA") to transform the hash result. Thus, when Alice needs to sign a message to send to Bob, she can use her private key to encrypt the hash result. Bob receives both the message and the digital signature. Bob can use Alice's public key to decrypt the signature, and then compare the plaintext result to the hash result that he computes by hashing the message himself. If the values are equal, Bob accepts the message because he is certain that it is from Alice and has arrived unchanged. If the values are not equal, Bob rejects the message because either the message or the signature was altered in transit. Other digital signature schemes (e.g., "DSS") transform the hash result with an algorithm (e.g., "DSA", "El Gamal") that cannot be directly used to encrypt data. Such a scheme creates a signature value from the hash and provides a way to verify the signature value, but does not provide a way to recover the hash result from the signature value. In some countries, such a scheme may improve exportability and avoid other legal constraints on usage. Alice sends the signature value to Bob along with both the message and its hash result. The algorithm enables Bob to use Alice's public signature key and the signature value to verify the hash result he receives. Then, as before, he compares that hash result she sent to the one that he computes by hashing the message himself."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [data-origin-authentication-service](data-origin-authentication-service.md)
- [data-integrity-service](data-integrity-service.md)
- [signer](signer.md)
- [digitized-signature](digitized-signature.md)
- [electronic-signature-e-signature](electronic-signature-e-signature.md)
- [message](message.md)
- [sender](sender.md)
- [transmission](transmission.md)
