---
term: POP3 AUTH
slug: pop3-auth
summary: A POP3 command [R1734] (better described as a transaction type, or subprotocol)
  by which a POP3 client optionally proposes a mechanism to a POP3 server to authenticate
  the client to the server and provide other security services.
summary_source: IETF RFC 4949
aliases: []
related_terms: []
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (I) A POP3 command [R1734] (better described as a transaction type, or subprotocol) by which a POP3 client optionally proposes a mechanism to a POP3 server to authenticate the client to the server and provide other security services. (See: POP3 APOP, IMAP4 AUTHENTICATE.)
>
> Tutorial: If the server accepts the proposal, the command is followed by performing a challenge-response authentication protocol and, optionally, negotiating a protection mechanism for
>
> subsequent POP3 interactions. The security mechanisms used by POP3 AUTH are those used by IMAP4.
> Link: https://datatracker.ietf.org/doc/html/rfc4949
