---
term: POP3 AUTH
slug: pop3-auth
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), a POP3 command [R1734]
  (better described as a transaction type, or subprotocol) by which a POP3 client
  optionally proposes a mechanism to a POP3 server to authenticate the client to the
  server and provide other security services. (See: POP3 APOP, IMAP4 AUTHENTICATE.)
  Tutorial: If the server accepts the proposal, the command is followed by performing
  a challenge-response authentication protocol and, optionally, negotiating a protection
  mechanism for subsequent POP3 interactions. The security mechanisms used by POP3
  AUTH are those used by IMAP4.'
aliases: []
related_terms:
- pop3-apop
- imap4-authenticate
- reference
- transaction
- client
- mechanism
- server
- authenticate
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), a POP3 command [R1734] (better described as a transaction type, or subprotocol) by which a POP3 client optionally proposes a mechanism to a POP3 server to authenticate the client to the server and provide other security services. (See: POP3 APOP, IMAP4 AUTHENTICATE.) Tutorial: If the server accepts the proposal, the command is followed by performing a challenge-response authentication protocol and, optionally, negotiating a protection mechanism for subsequent POP3 interactions. The security mechanisms used by POP3 AUTH are those used by IMAP4.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A POP3 command [R1734] (better described as a transaction type, or subprotocol) by which a POP3 client optionally proposes a mechanism to a POP3 server to authenticate the client to the server and provide other security services. (See: POP3 APOP, IMAP4 AUTHENTICATE.) Tutorial: If the server accepts the proposal, the command is followed by performing a challenge-response authentication protocol and, optionally, negotiating a protection mechanism for subsequent POP3 interactions. The security mechanisms used by POP3 AUTH are those used by IMAP4."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [pop3-apop](pop3-apop.md)
- [imap4-authenticate](imap4-authenticate.md)
- [reference](reference.md)
- [transaction](transaction.md)
- [client](client.md)
- [mechanism](mechanism.md)
- [server](server.md)
- [authenticate](authenticate.md)
