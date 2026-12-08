---
term: POP3 APOP
slug: pop3-apop
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), a POP3 command (better
  described as a transaction type, or subprotocol) by which a POP3 client optionally
  uses a keyed hash (based on MD5) to authenticate itself to a POP3 server and, depending
  on the server implementation, to protect against replay attacks. (See: CRAM, POP3
  AUTH, IMAP4 AUTHENTICATE.) Tutorial: The server includes a unique time stamp in
  its greeting to the client. The subsequent APOP command sent by the client to the
  server contains the client''s name and the hash result of applying MD5 to a string
  formed from both the time stamp and a shared secret value that is known only to
  the client and the server. APOP was designed to provide an alternative to using
  POP3''s USER and PASS (i.e., password) command pair, in which the client sends a
  cleartext password to the server.'
aliases: []
related_terms:
- challenge-response-authentication-mechanism-cram
- pop3-auth
- imap4-authenticate
- reference
- transaction
- client
- keyed-hash
- authenticate
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), a POP3 command (better described as a transaction type, or subprotocol) by which a POP3 client optionally uses a keyed hash (based on MD5) to authenticate itself to a POP3 server and, depending on the server implementation, to protect against replay attacks. (See: CRAM, POP3 AUTH, IMAP4 AUTHENTICATE.) Tutorial: The server includes a unique time stamp in its greeting to the client. The subsequent APOP command sent by the client to the server contains the client's name and the hash result of applying MD5 to a string formed from both the time stamp and a shared secret value that is known only to the client and the server. APOP was designed to provide an alternative to using POP3's USER and PASS (i.e., password) command pair, in which the client sends a cleartext password to the server.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A POP3 command (better described as a transaction type, or subprotocol) by which a POP3 client optionally uses a keyed hash (based on MD5) to authenticate itself to a POP3 server and, depending on the server implementation, to protect against replay attacks. (See: CRAM, POP3 AUTH, IMAP4 AUTHENTICATE.) Tutorial: The server includes a unique time stamp in its greeting to the client. The subsequent APOP command sent by the client to the server contains the client's name and the hash result of applying MD5 to a string formed from both the time stamp and a shared secret value that is known only to the client and the server. APOP was designed to provide an alternative to using POP3's USER and PASS (i.e., password) command pair, in which the client sends a cleartext password to the server."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [challenge-response-authentication-mechanism-cram](challenge-response-authentication-mechanism-cram.md)
- [pop3-auth](pop3-auth.md)
- [imap4-authenticate](imap4-authenticate.md)
- [reference](reference.md)
- [transaction](transaction.md)
- [client](client.md)
- [keyed-hash](keyed-hash.md)
- [authenticate](authenticate.md)
