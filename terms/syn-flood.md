---
term: SYN Flood
slug: syn-flood
manual_locked: false
summary: 'Per SANS, a denial of service attack that sends a host more TCP SYN packets
  (request to synchronize sequence numbers, used when opening a connection) than the
  protocol implementation can handle. Per IETF RFC 4949 (Informational / Cross-reference),
  a denial-of-service attack that sends a large number of TCP SYN (synchronize) packets
  to a host with the intent of disrupting the operation of that host. (See: blind
  attack, flooding.) Tutorial: This attack seeks to exploit a vulnerability in the
  TCP specification or in a TCP implementation. Normally, two hosts use a three-way
  exchange of packets to establish a TCP connection: (a) host 1 requests a connection
  by sending a SYN packet to host 2; (b) host 2 replies by sending a SYN-ACK (acknowledgement)
  packet to host 1; and (c) host 1 completes the connection by sending an ACK packet
  to host 2. To attack host 2, host 1 can send a series of TCP SYNs, each with a different
  phony source address. ([R2827] discusses how to use packet filtering to prevent
  such attacks from being launched from behind an Internet service provider''s aggregation
  point.) Host 2 treats each SYN as a request from a separate host, replies to each
  with a SYN-ACK, and waits to receive the matching ACKs. (The attacker can use random
  or unreachable sources addresses in the SYN packets, or can use source addresses
  that belong to third parties, that then become secondary victims.) For each SYN-ACK
  that is sent, the TCP process in host 2 needs some memory space to store state information
  while waiting for the matching ACK to be returned. If the matching ACK never arrives
  at host 2, a timer associated with the pending SYN-ACK will eventually expire and
  release the space. But if host 1 (or a cooperating group of hosts) can rapidly send
  many SYNs to host 2, host 2 will need to store state information for many pending
  SYN- ACKs and may run out of space. This can prevent host 2 from responding to legitimate
  connection requests from other hosts or even, if there are flaws in host 2''s TCP
  implementation, crash when the available space is exhausted.'
aliases: []
related_terms:
- blind-attack
- flooding
- denial-of-service
- attack
- sequence
- protocol
- implementation
- handle
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, a denial of service attack that sends a host more TCP SYN packets (request to synchronize sequence numbers, used when opening a connection) than the protocol implementation can handle. Per IETF RFC 4949 (Informational / Cross-reference), a denial-of-service attack that sends a large number of TCP SYN (synchronize) packets to a host with the intent of disrupting the operation of that host. (See: blind attack, flooding.) Tutorial: This attack seeks to exploit a vulnerability in the TCP specification or in a TCP implementation. Normally, two hosts use a three-way exchange of packets to establish a TCP connection: (a) host 1 requests a connection by sending a SYN packet to host 2; (b) host 2 replies by sending a SYN-ACK (acknowledgement) packet to host 1; and (c) host 1 completes the connection by sending an ACK packet to host 2. To attack host 2, host 1 can send a series of TCP SYNs, each with a different phony source address. ([R2827] discusses how to use packet filtering to prevent such attacks from being launched from behind an Internet service provider's aggregation point.) Host 2 treats each SYN as a request from a separate host, replies to each with a SYN-ACK, and waits to receive the matching ACKs. (The attacker can use random or unreachable sources addresses in the SYN packets, or can use source addresses that belong to third parties, that then become secondary victims.) For each SYN-ACK that is sent, the TCP process in host 2 needs some memory space to store state information while waiting for the matching ACK to be returned. If the matching ACK never arrives at host 2, a timer associated with the pending SYN-ACK will eventually expire and release the space. But if host 1 (or a cooperating group of hosts) can rapidly send many SYNs to host 2, host 2 will need to store state information for many pending SYN- ACKs and may run out of space. This can prevent host 2 from responding to legitimate connection requests from other hosts or even, if there are flaws in host 2's TCP implementation, crash when the available space is exhausted.

## Authoritative Sources
### SANS — SANS Glossary
> "A denial of service attack that sends a host more TCP SYN packets (request to synchronize sequence numbers, used when opening a connection) than the protocol implementation can handle."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A denial-of-service attack that sends a large number of TCP SYN (synchronize) packets to a host with the intent of disrupting the operation of that host. (See: blind attack, flooding.) Tutorial: This attack seeks to exploit a vulnerability in the TCP specification or in a TCP implementation. Normally, two hosts use a three-way exchange of packets to establish a TCP connection: (a) host 1 requests a connection by sending a SYN packet to host 2; (b) host 2 replies by sending a SYN-ACK (acknowledgement) packet to host 1; and (c) host 1 completes the connection by sending an ACK packet to host 2. To attack host 2, host 1 can send a series of TCP SYNs, each with a different phony source address. ([R2827] discusses how to use packet filtering to prevent such attacks from being launched from behind an Internet service provider's aggregation point.) Host 2 treats each SYN as a request from a separate host, replies to each with a SYN-ACK, and waits to receive the matching ACKs. (The attacker can use random or unreachable sources addresses in the SYN packets, or can use source addresses that belong to third parties, that then become secondary victims.) For each SYN-ACK that is sent, the TCP process in host 2 needs some memory space to store state information while waiting for the matching ACK to be returned. If the matching ACK never arrives at host 2, a timer associated with the pending SYN-ACK will eventually expire and release the space. But if host 1 (or a cooperating group of hosts) can rapidly send many SYNs to host 2, host 2 will need to store state information for many pending SYN- ACKs and may run out of space. This can prevent host 2 from responding to legitimate connection requests from other hosts or even, if there are flaws in host 2's TCP implementation, crash when the available space is exhausted."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [blind-attack](blind-attack.md)
- [flooding](flooding.md)
- [denial-of-service](denial-of-service.md)
- [attack](attack.md)
- [sequence](sequence.md)
- [protocol](protocol.md)
- [implementation](implementation.md)
- [handle](handle.md)
