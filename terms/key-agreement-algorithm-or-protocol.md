---
term: key agreement (algorithm or protocol)
slug: key-agreement-algorithm-or-protocol
manual_locked: false
summary: 'Per IETF RFC 4949, 1. (I) A key establishment method (especially one involving
  asymmetric cryptography) by which two or more entities, without prior arrangement
  except a public exchange of data (such as public keys), each can generate the same
  key value. That is, the method does not send a secret from one entity to the other;
  instead, both entities, without prior arrangement except a public exchange of data,
  can compute the same secret value, but that value cannot be computed by other, unauthorized
  entities. (See: Diffie-Hellman- Merkle, key establishment, KEA, MQV. Compare: key
  transport.) 2. (O) "A method for negotiating a key value on line without transferring
  the key, even in an encrypted form, e.g., the Diffie- Hellman technique." [X509]
  (See: Diffie-Hellman-Merkle.) 3. (O) "The procedure whereby two different parties
  generate shared symmetric keys such that any of the shared symmetric keys is a function
  of the information contributed by all legitimate participants, so that no party
  [alone] can predetermine the value of the key." [A9042] Example: A message originator
  and the intended recipient can each use their own private key and the other''s public
  key with the Diffie-Hellman-Merkle algorithm to first compute a shared secret value
  and, from that value, derive a session key to encrypt the message.'
aliases: []
related_terms:
- diffie-hellman-merkle
- key-establishment
- kea
- mqv
- key-transport
- asymmetric-cryptography
- public
- value
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949, 1. (I) A key establishment method (especially one involving asymmetric cryptography) by which two or more entities, without prior arrangement except a public exchange of data (such as public keys), each can generate the same key value. That is, the method does not send a secret from one entity to the other; instead, both entities, without prior arrangement except a public exchange of data, can compute the same secret value, but that value cannot be computed by other, unauthorized entities. (See: Diffie-Hellman- Merkle, key establishment, KEA, MQV. Compare: key transport.) 2. (O) "A method for negotiating a key value on line without transferring the key, even in an encrypted form, e.g., the Diffie- Hellman technique." [X509] (See: Diffie-Hellman-Merkle.) 3. (O) "The procedure whereby two different parties generate shared symmetric keys such that any of the shared symmetric keys is a function of the information contributed by all legitimate participants, so that no party [alone] can predetermine the value of the key." [A9042] Example: A message originator and the intended recipient can each use their own private key and the other's public key with the Diffie-Hellman-Merkle algorithm to first compute a shared secret value and, from that value, derive a session key to encrypt the message.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949
> "1. (I) A key establishment method (especially one involving asymmetric cryptography) by which two or more entities, without prior arrangement except a public exchange of data (such as public keys), each can generate the same key value. That is, the method does not send a secret from one entity to the other; instead, both entities, without prior arrangement except a public exchange of data, can compute the same secret value, but that value cannot be computed by other, unauthorized entities. (See: Diffie-Hellman- Merkle, key establishment, KEA, MQV. Compare: key transport.) 2. (O) "A method for negotiating a key value on line without transferring the key, even in an encrypted form, e.g., the Diffie- Hellman technique." [X509] (See: Diffie-Hellman-Merkle.) 3. (O) "The procedure whereby two different parties generate shared symmetric keys such that any of the shared symmetric keys is a function of the information contributed by all legitimate participants, so that no party [alone] can predetermine the value of the key." [A9042] Example: A message originator and the intended recipient can each use their own private key and the other's public key with the Diffie-Hellman-Merkle algorithm to first compute a shared secret value and, from that value, derive a session key to encrypt the message."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [diffie-hellman-merkle](diffie-hellman-merkle.md)
- [key-establishment](key-establishment.md)
- [kea](kea.md)
- [mqv](mqv.md)
- [key-transport](key-transport.md)
- [asymmetric-cryptography](asymmetric-cryptography.md)
- [public](public.md)
- [value](value.md)
