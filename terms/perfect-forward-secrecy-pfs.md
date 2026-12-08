---
term: Perfect Forward Secrecy (PFS)
slug: perfect-forward-secrecy-pfs
manual_locked: false
summary: 'Per NIST CSRC (NIST SP 800-77), an option available during quick mode that
  causes a new shared secret to be created through a Diffie-Hellman exchange for each
  IPsec SA. Per IETF RFC 4949 (Informational / Cross-reference), for a key agreement
  protocol, the property that compromises long-term keying material does not compromise
  session keys that were previously derived from the long-term material. (Compare:
  public-key forward secrecy.) Usage: Some existing RFCs use this term but either
  do not define it or do not define it precisely. While preparing this Glossary, we
  found this to be a muddled area. Experts did not agree. For all practical purposes,
  the literature defines "perfect forward secrecy" by stating the Diffie-Hellman-Merkle
  algorithm. The term "public-key forward secrecy" (suggested by Hilarie Orman) and
  the definition stated for it in this Glossary were crafted to be compatible with
  current Internet documents, yet be narrow and leave room for improved terminology.
  Challenge to the Internet security community: We need a taxonomy of terms and definitions
  to cover the basic properties discussed here for the full range of cryptographic
  algorithms and protocols used in Internet Standards: Involvement of session keys
  vs. long-term keys: Experts disagree about the basic ideas involved: - One concept
  of "forward secrecy" is that, given observations of the operation of a key establishment
  protocol up to time t, and given some of the session keys derived from those protocol
  runs, you cannot derive unknown past session keys or future session keys. - A related
  property is that, given observations of the protocol and knowledge of the derived
  session keys, you cannot derive one or more of the long-term private keys. - The
  "I" definition presented above involves a third concept of "forward secrecy" that
  refers to the effect of the compromise of long-term keys. - All three concepts involve
  the idea that a compromise of "this" encryption key is not supposed to compromise
  the "next" one. There also is the idea that compromise of a single key will compromise
  only the data protected by the single key. In Internet literature, the focus has
  been on protection against decryption of back traffic in the event of a compromise
  of secret key material held by one or both parties to a communication. Forward vs.
  backward: Experts are unhappy with the word "forward", because compromise of "this"
  encryption key also is not supposed to compromise the "previous" one, which is "backward"
  rather than forward. In S/KEY, if the key used at time t is compromised, then all
  keys used prior to that are compromised. If the "long-term" key (i.e., the base
  of the hashing scheme) is compromised, then all keys past and future are compromised;
  thus, you could say that S/KEY has neither forward nor backward secrecy. Asymmetric
  cryptography vs. symmetric: Experts disagree about forward secrecy in the context
  of symmetric cryptographic systems. In the absence of asymmetric cryptography, compromise
  of any long- term key seems to compromise any session key derived from the long-term
  key. For example, Kerberos isn''t forward secret, because compromising a client''s
  password (thus compromising the key shared by the client and the authentication
  server) compromises future session keys shared by the client and the ticket-granting
  server. Ordinary forward secrecy vs. "perfect" forward secret: Experts disagree
  about the difference between these two. Some say there is no difference, and some
  say that the initial naming was unfortunate and suggest dropping the word "perfect".
  Some suggest using "forward secrecy" for the case where one long-term private key
  is compromised, and adding "perfect" for when both private keys (or, when the protocol
  is multi-party, all private keys) are compromised. Acknowledgements: Bill Burr,
  Burt Kaliski, Steve Kent, Paul Van Oorschot, Jonathan Trostle, Michael Wiener, and,
  especially, Hilarie Orman contributed ideas to this discussion.'
aliases:
- Perfect Forward Secrecy
- PFS
- public-key forward secrecy (PFS)
- public-key forward secrecy
related_terms:
- quick-mode
- shared-secret
- diffie-hellman
- internet-protocol-security-ipsec
- reference
- key-agreement
- protocol
- keying-material
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77)
  url: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77)
  url: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77)
  url: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77)
  url: https://csrc.nist.gov/glossary/term/pfs
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (NIST SP 800-77), an option available during quick mode that causes a new shared secret to be created through a Diffie-Hellman exchange for each IPsec SA. Per IETF RFC 4949 (Informational / Cross-reference), for a key agreement protocol, the property that compromises long-term keying material does not compromise session keys that were previously derived from the long-term material. (Compare: public-key forward secrecy.) Usage: Some existing RFCs use this term but either do not define it or do not define it precisely. While preparing this Glossary, we found this to be a muddled area. Experts did not agree. For all practical purposes, the literature defines "perfect forward secrecy" by stating the Diffie-Hellman-Merkle algorithm. The term "public-key forward secrecy" (suggested by Hilarie Orman) and the definition stated for it in this Glossary were crafted to be compatible with current Internet documents, yet be narrow and leave room for improved terminology. Challenge to the Internet security community: We need a taxonomy of terms and definitions to cover the basic properties discussed here for the full range of cryptographic algorithms and protocols used in Internet Standards: Involvement of session keys vs. long-term keys: Experts disagree about the basic ideas involved: - One concept of "forward secrecy" is that, given observations of the operation of a key establishment protocol up to time t, and given some of the session keys derived from those protocol runs, you cannot derive unknown past session keys or future session keys. - A related property is that, given observations of the protocol and knowledge of the derived session keys, you cannot derive one or more of the long-term private keys. - The "I" definition presented above involves a third concept of "forward secrecy" that refers to the effect of the compromise of long-term keys. - All three concepts involve the idea that a compromise of "this" encryption key is not supposed to compromise the "next" one. There also is the idea that compromise of a single key will compromise only the data protected by the single key. In Internet literature, the focus has been on protection against decryption of back traffic in the event of a compromise of secret key material held by one or both parties to a communication. Forward vs. backward: Experts are unhappy with the word "forward", because compromise of "this" encryption key also is not supposed to compromise the "previous" one, which is "backward" rather than forward. In S/KEY, if the key used at time t is compromised, then all keys used prior to that are compromised. If the "long-term" key (i.e., the base of the hashing scheme) is compromised, then all keys past and future are compromised; thus, you could say that S/KEY has neither forward nor backward secrecy. Asymmetric cryptography vs. symmetric: Experts disagree about forward secrecy in the context of symmetric cryptographic systems. In the absence of asymmetric cryptography, compromise of any long- term key seems to compromise any session key derived from the long-term key. For example, Kerberos isn't forward secret, because compromising a client's password (thus compromising the key shared by the client and the authentication server) compromises future session keys shared by the client and the ticket-granting server. Ordinary forward secrecy vs. "perfect" forward secret: Experts disagree about the difference between these two. Some say there is no difference, and some say that the initial naming was unfortunate and suggest dropping the word "perfect". Some suggest using "forward secrecy" for the case where one long-term private key is compromised, and adding "perfect" for when both private keys (or, when the protocol is multi-party, all private keys) are compromised. Acknowledgements: Bill Burr, Burt Kaliski, Steve Kent, Paul Van Oorschot, Jonathan Trostle, Michael Wiener, and, especially, Hilarie Orman contributed ideas to this discussion.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-77)
> "An option available during quick mode that causes a new shared secret to be created through a Diffie-Hellman exchange for each IPsec SA."
> Link: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy

### NIST CSRC — NIST CSRC (NIST SP 800-77 Rev. 1)
> "An option that causes a new secret key to be created and shared through a new Diffie-Hellman key exchange for each IPsec SA. This provides protection against the use of compromised old keys that could be used to attack the newer derived keys still in use for integrity and confidentiality protection."
> Link: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "For a key agreement protocol, the property that compromises long-term keying material does not compromise session keys that were previously derived from the long-term material. (Compare: public-key forward secrecy.) Usage: Some existing RFCs use this term but either do not define it or do not define it precisely. While preparing this Glossary, we found this to be a muddled area. Experts did not agree. For all practical purposes, the literature defines "perfect forward secrecy" by stating the Diffie-Hellman-Merkle algorithm. The term "public-key forward secrecy" (suggested by Hilarie Orman) and the definition stated for it in this Glossary were crafted to be compatible with current Internet documents, yet be narrow and leave room for improved terminology. Challenge to the Internet security community: We need a taxonomy of terms and definitions to cover the basic properties discussed here for the full range of cryptographic algorithms and protocols used in Internet Standards: Involvement of session keys vs. long-term keys: Experts disagree about the basic ideas involved: - One concept of "forward secrecy" is that, given observations of the operation of a key establishment protocol up to time t, and given some of the session keys derived from those protocol runs, you cannot derive unknown past session keys or future session keys. - A related property is that, given observations of the protocol and knowledge of the derived session keys, you cannot derive one or more of the long-term private keys. - The "I" definition presented above involves a third concept of "forward secrecy" that refers to the effect of the compromise of long-term keys. - All three concepts involve the idea that a compromise of "this" encryption key is not supposed to compromise the "next" one. There also is the idea that compromise of a single key will compromise only the data protected by the single key. In Internet literature, the focus has been on protection against decryption of back traffic in the event of a compromise of secret key material held by one or both parties to a communication. Forward vs. backward: Experts are unhappy with the word "forward", because compromise of "this" encryption key also is not supposed to compromise the "previous" one, which is "backward" rather than forward. In S/KEY, if the key used at time t is compromised, then all keys used prior to that are compromised. If the "long-term" key (i.e., the base of the hashing scheme) is compromised, then all keys past and future are compromised; thus, you could say that S/KEY has neither forward nor backward secrecy. Asymmetric cryptography vs. symmetric: Experts disagree about forward secrecy in the context of symmetric cryptographic systems. In the absence of asymmetric cryptography, compromise of any long- term key seems to compromise any session key derived from the long-term key. For example, Kerberos isn't forward secret, because compromising a client's password (thus compromising the key shared by the client and the authentication server) compromises future session keys shared by the client and the ticket-granting server. Ordinary forward secrecy vs. "perfect" forward secret: Experts disagree about the difference between these two. Some say there is no difference, and some say that the initial naming was unfortunate and suggest dropping the word "perfect". Some suggest using "forward secrecy" for the case where one long-term private key is compromised, and adding "perfect" for when both private keys (or, when the protocol is multi-party, all private keys) are compromised. Acknowledgements: Bill Burr, Burt Kaliski, Steve Kent, Paul Van Oorschot, Jonathan Trostle, Michael Wiener, and, especially, Hilarie Orman contributed ideas to this discussion."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### NIST CSRC — NIST CSRC (NIST SP 800-77)
> "An option available during quick mode that causes a new shared secret to be created through a Diffie-Hellman exchange for each IPsec SA."
> Link: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy

### NIST CSRC — NIST CSRC (NIST SP 800-77 Rev. 1)
> "An option that causes a new secret key to be created and shared through a new Diffie-Hellman key exchange for each IPsec SA. This provides protection against the use of compromised old keys that could be used to attack the newer derived keys still in use for integrity and confidentiality protection."
> Link: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy

### NIST CSRC — NIST CSRC (NIST SP 800-77)
> "An option available during quick mode that causes a new shared secret to be created through a Diffie-Hellman exchange for each IPsec SA."
> Link: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy

### NIST CSRC — NIST CSRC (NIST SP 800-77 Rev. 1)
> "An option that causes a new secret key to be created and shared through a new Diffie-Hellman key exchange for each IPsec SA. This provides protection against the use of compromised old keys that could be used to attack the newer derived keys still in use for integrity and confidentiality protection."
> Link: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy

### NIST CSRC — NIST CSRC (NIST SP 800-77)
> "An option available during quick mode that causes a new shared secret to be created through a Diffie-Hellman exchange for each IPsec SA."
> Link: https://csrc.nist.gov/glossary/term/pfs

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "For a key-agreement protocol based on asymmetric cryptography, the property that ensures that a session key derived from a set of long-term public and private keys will not be compromised if one of the private keys is compromised in the future. (See: Usage note and other discussion under "perfect forward secrecy".)"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [quick-mode](quick-mode.md)
- [shared-secret](shared-secret.md)
- [diffie-hellman](diffie-hellman.md)
- [internet-protocol-security-ipsec](internet-protocol-security-ipsec.md)
- [reference](reference.md)
- [key-agreement](key-agreement.md)
- [protocol](protocol.md)
- [keying-material](keying-material.md)
