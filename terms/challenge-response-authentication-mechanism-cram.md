---
term: Challenge-Response Authentication Mechanism (CRAM)
slug: challenge-response-authentication-mechanism-cram
summary: 'A mechanism [R2195], intended for use with IMAP4 AUTHENTICATE, by which
  an IMAP4 client uses a keyed hash [R2104] to authenticate itself to an IMAP4 server.
  Tutorial: The server includes a unique time stamp in its ready response to the client.'
summary_source: IETF RFC 4949
aliases:
- CRAM
related_terms: []
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (I) /IMAP4/ A mechanism [R2195], intended for use with IMAP4 AUTHENTICATE, by which an IMAP4 client uses a keyed hash [R2104] to authenticate itself to an IMAP4 server. (See: POP3 APOP.)
>
> Tutorial: The server includes a unique time stamp in its ready response to the client. The client replies with the client's name and the hash result of applying MD5 to a string formed from concatenating the time stamp with a shared secret that is known only to the client and the server.
> Link: https://datatracker.ietf.org/doc/html/rfc4949
