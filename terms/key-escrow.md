---
term: key escrow
slug: key-escrow
summary: The retention of the private component of the key pair associated with a
  subscriber’s encryption certificate to support key recovery.
summary_source: NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
aliases: []
related_terms:
- key-recovery
review_status: sourced
sources:
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
  url: https://csrc.nist.gov/glossary/term/key_escrow
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-32)
  url: https://csrc.nist.gov/glossary/term/key_escrow
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
> The retention of the private component of the key pair associated with a subscriber’s encryption certificate to support key recovery.
> Link: https://csrc.nist.gov/glossary/term/key_escrow

### NIST CSRC — NIST CSRC (NIST SP 800-32)
> A deposit of the private key of a subscriber and other pertinent information pursuant to an escrow agreement or similar contract binding upon the subscriber, the terms of which require one or more agents to hold the subscriber's private key for the benefit of the subscriber, an employer, or other party, upon provisions set forth in the agreement.
> Link: https://csrc.nist.gov/glossary/term/key_escrow

### IETF RFC 4949 — IETF RFC 4949
> (N) A key recovery technique for storing knowledge of a cryptographic key or parts thereof in the custody of one or more third parties called "escrow agents", so that the key can be recovered and used in specified circumstances. (Compare: key encapsulation.)
>
> Tutorial: Key escrow is typically implemented with split knowledge techniques. For example, the Escrowed Encryption Standard [FP185] entrusts two components of a device-unique split key to separate escrow agents. The agents provide the components only to someone legally authorized to conduct electronic surveillance of telecommunications encrypted by that specific device. The components are used to reconstruct the device-unique key, and it is used to obtain the session key needed to decrypt communications.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [key-recovery](key-recovery.md)
