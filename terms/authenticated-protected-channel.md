---
term: authenticated protected channel
slug: authenticated-protected-channel
manual_locked: false
summary: Per NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4), an encrypted communication
  channel that uses approved cryptography in which the connection initiator (client)
  has authenticated the recipient (server). Authenticated protected channels are encrypted
  to provide confidentiality and protection against active intermediaries and are
  frequently used in the user authentication process. Transport Layer Security (TLS)
  and Datagram Transport Layer Security (DTLS) [RFC 9325] are examples of authenticated
  protected channels in which the certificate presented by the recipient is verified
  by the initiator. Unless otherwise specified, authenticated protected channels do
  not require the server to authenticate the client. Authentication of the server
  is often accomplished through a certificate chain that leads to a trusted root rather
  than individually with each server.
aliases: []
related_terms:
- channel
- approved-cryptography
- client
- server
- confidentiality
- protection
- authentication
- process
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4)
  url: https://csrc.nist.gov/glossary/term/authenticated_protected_channel
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2022)
  url: https://csrc.nist.gov/glossary/term/authenticated_protected_channel
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/authenticated_protected_channel
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 1800-12b)
  url: https://csrc.nist.gov/glossary/term/authenticated_protected_channel
---

## Summary
Per NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4), an encrypted communication channel that uses approved cryptography in which the connection initiator (client) has authenticated the recipient (server). Authenticated protected channels are encrypted to provide confidentiality and protection against active intermediaries and are frequently used in the user authentication process. Transport Layer Security (TLS) and Datagram Transport Layer Security (DTLS) [RFC 9325] are examples of authenticated protected channels in which the certificate presented by the recipient is verified by the initiator. Unless otherwise specified, authenticated protected channels do not require the server to authenticate the client. Authentication of the server is often accomplished through a certificate chain that leads to a trusted root rather than individually with each server.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4)
> "An encrypted communication channel that uses approved cryptography in which the connection initiator (client) has authenticated the recipient (server). Authenticated protected channels are encrypted to provide confidentiality and protection against active intermediaries and are frequently used in the user authentication process. Transport Layer Security (TLS) and Datagram Transport Layer Security (DTLS) [RFC 9325] are examples of authenticated protected channels in which the certificate presented by the recipient is verified by the initiator. Unless otherwise specified, authenticated protected channels do not require the server to authenticate the client. Authentication of the server is often accomplished through a certificate chain that leads to a trusted root rather than individually with each server."
> Link: https://csrc.nist.gov/glossary/term/authenticated_protected_channel

### NIST CSRC — NIST CSRC (CNSSI 4009-2022)
> "An encrypted communication channel that uses approved cryptography where the connection initiator (client) has authenticated the recipient (server)."
> Link: https://csrc.nist.gov/glossary/term/authenticated_protected_channel

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "An encrypted communication channel that uses approved cryptography where the connection initiator (client) has authenticated the recipient (server). Authenticated protected channels provide confidentiality and MitM protection and are frequently used in the user authentication process. Transport Layer Security (TLS) [BCP 195] is an example of an authenticated protected channel where the certificate presented by the recipient is verified by the initiator. Unless otherwise specified, authenticated protected channels do not require the server to authenticate the client. Authentication of the server is often accomplished through a certificate chain leading to a trusted root rather than individually with each server."
> Link: https://csrc.nist.gov/glossary/term/authenticated_protected_channel

### NIST CSRC — NIST CSRC (NIST SP 1800-12b)
> "An encrypted channel that uses approved cryptography where the connection initiator (client) has authenticated the recipient (server)."
> Link: https://csrc.nist.gov/glossary/term/authenticated_protected_channel

## Related Terms
- [channel](channel.md)
- [approved-cryptography](approved-cryptography.md)
- [client](client.md)
- [server](server.md)
- [confidentiality](confidentiality.md)
- [protection](protection.md)
- [authentication](authentication.md)
- [process](process.md)
