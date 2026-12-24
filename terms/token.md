---
term: token
slug: token
manual_locked: false
summary: Something that the claimant possesses and controls (such as a key or password)
  that is used to authenticate a claim. See cryptographic token.
summary_source: NIST CSRC (CNSSI 4009-2015)
aliases: []
related_terms:
- dongle
- cryptographic-token
- capability-token
- password
- authenticate
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015)
  url: https://csrc.nist.gov/glossary/term/token
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-12 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/token
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/token
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
  url: https://csrc.nist.gov/glossary/term/token
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 1800-17b, NIST SP 1800-17c)
  url: https://csrc.nist.gov/glossary/term/token
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 7711)
  url: https://csrc.nist.gov/glossary/term/token
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 8301)
  url: https://csrc.nist.gov/glossary/term/token
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/token
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: Huntress
  ref: Huntress Cybersecurity 101
  url: https://www.huntress.com/cybersecurity-education/cybersecurity-101
---

### NIST CSRC — NIST CSRC (CNSSI 4009-2015)
> "Something that the claimant possesses and controls (such as a key or password) that is used to authenticate a claim. See cryptographic token."
> Link: https://csrc.nist.gov/glossary/term/token

### NIST CSRC — NIST CSRC (NIST SP 800-12 Rev. 1)
> "Something that the Claimant possesses and controls (typically a key or password) that is used to authenticate the Claimant’s identity."
> Link: https://csrc.nist.gov/glossary/term/token

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "See Authenticator."
> Link: https://csrc.nist.gov/glossary/term/token

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
> "A portable, user-controlled, physical device (e.g., smart card or memory stick) used to store cryptographic information and possibly also perform cryptographic functions."
> Link: https://csrc.nist.gov/glossary/term/token

### NIST CSRC — NIST CSRC (NIST SP 1800-17b, NIST SP 1800-17c)
> "See Authenticator"
> Link: https://csrc.nist.gov/glossary/term/token

### NIST CSRC — NIST CSRC (NISTIR 7711)
> "A physical object a user possesses and controls that is used to authenticate the user’s identity."
> Link: https://csrc.nist.gov/glossary/term/token

### NIST CSRC — NIST CSRC (NISTIR 8301)
> "A representation of a particular asset that typically relies on a blockchain or other types of distributed ledgers."
> Link: https://csrc.nist.gov/glossary/term/token

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> "Something that the Claimant possesses and controls (typically a cryptographic module or password) that is used to authenticate the Claimant’s identity."
> Link: https://csrc.nist.gov/glossary/term/token

### IETF RFC 4949 — IETF RFC 4949
> 1. (I) /cryptography/ See: cryptographic token. (Compare: dongle.)
>
> 2. (I) /access control/ An object that is used to control access and is passed between cooperating entities in a protocol that synchronizes use of a shared resource. Usually, the entity that currently holds the token has exclusive access to the resource. (See: capability token.)
>
> Usage: This term is heavily overloaded in the computing literature; therefore, IDOCs SHOULD NOT use this term with any definition other than 1 or 2.
>
> 3a. (D) /authentication/ A data object or a physical device used to verify an identity in an authentication process.
>
> 3b. (D) /U.S. Government/ Something that the claimant in an authentication process (i.e., the entity that claims an identity) possesses and controls, and uses to prove the claim during the verification step of the process. [SP63]
>
> Deprecated usage: IDOCs SHOULD NOT use this term with definitions 3a and 3b; instead, use more specifically descriptive and
>
> informative terms such as "authentication information" or "cryptographic token", depending on what is meant.
>
> NIST defines four types of claimant tokens for electronic authentication in an information system [SP63]. IDOCs SHOULD NOT use these four NIST terms; they mix concepts in potentially confusing ways and duplicate the meaning of better-established terms. These four terms can be avoided by using more specifically descriptive terms as follows:
> - NIST "hard token": A hardware device that contains a protected cryptographic key. (This is a type of "cryptographic token", and the key is a type of "authentication information".)
> - NIST "one-time password device token": A personal hardware device that generates one-time passwords. (One-time passwords are typically generated cryptographically. Therefore, this is a type of "cryptographic token", and the key is a type of "authentication information".)
> - NIST "soft token": A cryptographic key that typically is stored on disk or some other magnetic media. (The key is a type of "authentication information"; "authentication key" would be a better description.)
> - NIST "password token": A secret data value that the claimant memorizes. (This is a "password" that is being used as "authentication information".)
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### Huntress — Huntress Cybersecurity 101
> "A token serves as a substitute for more sensitive information, making computer systems both more secure and efficient. Instead of constantly passing around passwords or other critical data, systems use tokens as safe representatives."
> Link: https://www.huntress.com/cybersecurity-education/cybersecurity-101

## Related Terms
- [dongle](dongle.md)
- [cryptographic-token](cryptographic-token.md)
- [capability-token](capability-token.md)
- [password](password.md)
- [authenticate](authenticate.md)
