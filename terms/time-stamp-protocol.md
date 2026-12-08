---
term: Time-Stamp Protocol
slug: time-stamp-protocol
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), an Internet protocol
  (RFC 3161) that specifies how a client requests and receives a time stamp from a
  server for a data object held by the client. Tutorial: The protocol describes the
  format of (a) a request sent to a time-stamp authority and (b) the response that
  is returned containing a time stamp. The authority creates the stamp by concatenating
  (a) a hash value of the input data object with (b) a UTC time value and other parameters
  (policy OID, serial number, indication of time accuracy, nonce, DN of the authority,
  and various extensions), and then signing that dataset with the authority''s private
  key as specified in CMS. Such an authority typically would operate as a trusted
  third-party service, but other operational models might be used.'
aliases: []
related_terms:
- reference
- internet-protocol-ip
- client
- time-stamp
- server
- object
- protocol
- authority
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), an Internet protocol (RFC 3161) that specifies how a client requests and receives a time stamp from a server for a data object held by the client. Tutorial: The protocol describes the format of (a) a request sent to a time-stamp authority and (b) the response that is returned containing a time stamp. The authority creates the stamp by concatenating (a) a hash value of the input data object with (b) a UTC time value and other parameters (policy OID, serial number, indication of time accuracy, nonce, DN of the authority, and various extensions), and then signing that dataset with the authority's private key as specified in CMS. Such an authority typically would operate as a trusted third-party service, but other operational models might be used.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "An Internet protocol (RFC 3161) that specifies how a client requests and receives a time stamp from a server for a data object held by the client. Tutorial: The protocol describes the format of (a) a request sent to a time-stamp authority and (b) the response that is returned containing a time stamp. The authority creates the stamp by concatenating (a) a hash value of the input data object with (b) a UTC time value and other parameters (policy OID, serial number, indication of time accuracy, nonce, DN of the authority, and various extensions), and then signing that dataset with the authority's private key as specified in CMS. Such an authority typically would operate as a trusted third-party service, but other operational models might be used."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [reference](reference.md)
- [internet-protocol-ip](internet-protocol-ip.md)
- [client](client.md)
- [time-stamp](time-stamp.md)
- [server](server.md)
- [object](object.md)
- [protocol](protocol.md)
- [authority](authority.md)
