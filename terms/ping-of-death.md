---
term: ping of death
slug: ping-of-death
manual_locked: false
summary: 'Per IETF RFC 4949 (Deprecated usage), a denial-of-service attack that sends
  an improperly large ICMP echo request packet (a "ping") with the intent of causing
  the destination system to fail. (See: ping sweep, teardrop.) Deprecated Term: IDOCs
  SHOULD NOT use this term; instead, use "ping packet overflow attack" or some other
  term that is specific with regard to the attack mechanism. Tutorial: This attack
  seeks to exploit an implementation vulnerability. The IP specification requires
  hosts to be prepared to accept datagrams of up to 576 octets, but also permits IP
  datagrams to be up to 65,535 octets long. If an IP implementation does not properly
  handle very long IP packets, the ping packet may overflow the input buffer and cause
  a fatal system error.'
aliases: []
related_terms:
- ping-sweep
- deprecated
- service
- attack
- packet
- intent
- backup
- specific
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Deprecated usage)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Deprecated usage), a denial-of-service attack that sends an improperly large ICMP echo request packet (a "ping") with the intent of causing the destination system to fail. (See: ping sweep, teardrop.) Deprecated Term: IDOCs SHOULD NOT use this term; instead, use "ping packet overflow attack" or some other term that is specific with regard to the attack mechanism. Tutorial: This attack seeks to exploit an implementation vulnerability. The IP specification requires hosts to be prepared to accept datagrams of up to 576 octets, but also permits IP datagrams to be up to 65,535 octets long. If an IP implementation does not properly handle very long IP packets, the ping packet may overflow the input buffer and cause a fatal system error.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Deprecated usage)
> "A denial-of-service attack that sends an improperly large ICMP echo request packet (a "ping") with the intent of causing the destination system to fail. (See: ping sweep, teardrop.) Deprecated Term: IDOCs SHOULD NOT use this term; instead, use "ping packet overflow attack" or some other term that is specific with regard to the attack mechanism. Tutorial: This attack seeks to exploit an implementation vulnerability. The IP specification requires hosts to be prepared to accept datagrams of up to 576 octets, but also permits IP datagrams to be up to 65,535 octets long. If an IP implementation does not properly handle very long IP packets, the ping packet may overflow the input buffer and cause a fatal system error."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [ping-sweep](ping-sweep.md)
- [deprecated](deprecated.md)
- [service](service.md)
- [attack](attack.md)
- [packet](packet.md)
- [intent](intent.md)
- [backup](backup.md)
- [specific](specific.md)
