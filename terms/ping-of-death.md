---
term: Ping of Death
slug: ping-of-death
manual_locked: false
summary: 'Per SANS, an attack that sends an improperly large ICMP echo request packet
  (a "ping") with the intent of overflowing the input buffers of the destination machine
  and causing it to crash. Per IETF RFC 4949 (Deprecated usage), a denial-of-service
  attack that sends an improperly large ICMP echo request packet (a "ping") with the
  intent of causing the destination system to fail. (See: ping sweep, teardrop.) Deprecated
  Term: IDOCs SHOULD NOT use this term; instead, use "ping packet overflow attack"
  or some other term that is specific with regard to the attack mechanism. Tutorial:
  This attack seeks to exploit an implementation vulnerability. The IP specification
  requires hosts to be prepared to accept datagrams of up to 576 octets, but also
  permits IP datagrams to be up to 65,535 octets long. If an IP implementation does
  not properly handle very long IP packets, the ping packet may overflow the input
  buffer and cause a fatal system error.'
aliases: []
related_terms:
- ping-sweep
- attack
- echo-request
- packet
- intent
- deprecated
- service
- backup
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Deprecated usage)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, an attack that sends an improperly large ICMP echo request packet (a "ping") with the intent of overflowing the input buffers of the destination machine and causing it to crash. Per IETF RFC 4949 (Deprecated usage), a denial-of-service attack that sends an improperly large ICMP echo request packet (a "ping") with the intent of causing the destination system to fail. (See: ping sweep, teardrop.) Deprecated Term: IDOCs SHOULD NOT use this term; instead, use "ping packet overflow attack" or some other term that is specific with regard to the attack mechanism. Tutorial: This attack seeks to exploit an implementation vulnerability. The IP specification requires hosts to be prepared to accept datagrams of up to 576 octets, but also permits IP datagrams to be up to 65,535 octets long. If an IP implementation does not properly handle very long IP packets, the ping packet may overflow the input buffer and cause a fatal system error.

## Authoritative Sources
### SANS — SANS Glossary
> "An attack that sends an improperly large ICMP echo request packet (a "ping") with the intent of overflowing the input buffers of the destination machine and causing it to crash."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### IETF RFC 4949 — IETF RFC 4949 (Deprecated usage)
> "A denial-of-service attack that sends an improperly large ICMP echo request packet (a "ping") with the intent of causing the destination system to fail. (See: ping sweep, teardrop.) Deprecated Term: IDOCs SHOULD NOT use this term; instead, use "ping packet overflow attack" or some other term that is specific with regard to the attack mechanism. Tutorial: This attack seeks to exploit an implementation vulnerability. The IP specification requires hosts to be prepared to accept datagrams of up to 576 octets, but also permits IP datagrams to be up to 65,535 octets long. If an IP implementation does not properly handle very long IP packets, the ping packet may overflow the input buffer and cause a fatal system error."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [ping-sweep](ping-sweep.md)
- [attack](attack.md)
- [echo-request](echo-request.md)
- [packet](packet.md)
- [intent](intent.md)
- [deprecated](deprecated.md)
- [service](service.md)
- [backup](backup.md)
