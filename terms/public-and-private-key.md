---
term: Public and Private Key
slug: public-and-private-key
manual_locked: false
summary: Per NIST CSRC (NISTIR 7966), public and private keys are two very large numbers
  that (through advanced mathematics) have a unique relationship, whereby information
  encrypted with one number (key) can only be decrypted with the other number (key)
  and vice versa. In order to leverage this characteristic for security operations,
  once two numbers are mathematically selected (generated), one is kept secret (private
  key) and the other is shared (public key). The holder of the private key can then
  authenticate themselves to another party who has the public key. Alternatively,
  a public key may be used by one party to send a confidential message to the holder
  of the corresponding private key. With SSH, the identity key is a private key and
  authorized keys are public keys.
aliases: []
related_terms:
- public
- relationship
- information
- security-operations-secops
- secret
- private-key
- public-key
- authenticate
review_status: sourced_draft
review_reasons: []
sources:
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 7966)
  url: https://csrc.nist.gov/glossary/term/public_and_private_key
---

## Summary
Per NIST CSRC (NISTIR 7966), public and private keys are two very large numbers that (through advanced mathematics) have a unique relationship, whereby information encrypted with one number (key) can only be decrypted with the other number (key) and vice versa. In order to leverage this characteristic for security operations, once two numbers are mathematically selected (generated), one is kept secret (private key) and the other is shared (public key). The holder of the private key can then authenticate themselves to another party who has the public key. Alternatively, a public key may be used by one party to send a confidential message to the holder of the corresponding private key. With SSH, the identity key is a private key and authorized keys are public keys.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NISTIR 7966)
> "Public and private keys are two very large numbers that (through advanced mathematics) have a unique relationship, whereby information encrypted with one number (key) can only be decrypted with the other number (key) and vice versa. In order to leverage this characteristic for security operations, once two numbers are mathematically selected (generated), one is kept secret (private key) and the other is shared (public key). The holder of the private key can then authenticate themselves to another party who has the public key. Alternatively, a public key may be used by one party to send a confidential message to the holder of the corresponding private key. With SSH, the identity key is a private key and authorized keys are public keys."
> Link: https://csrc.nist.gov/glossary/term/public_and_private_key

## Related Terms
- [public](public.md)
- [relationship](relationship.md)
- [information](information.md)
- [security-operations-secops](security-operations-secops.md)
- [secret](secret.md)
- [private-key](private-key.md)
- [public-key](public-key.md)
- [authenticate](authenticate.md)
