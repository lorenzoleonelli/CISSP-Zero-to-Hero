---
term: blind attack
slug: blind-attack
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), a type of network-based
  attack method that does not require the attacking entity to receive data traffic
  from the attacked entity; i.e., the attacker does not need to "see" data packets
  sent by the victim. Example: SYN flood. Tutorial: If an attack method is blind,
  the attacker''s packets can carry (a) a false IP source address (making it difficult
  for the victim to find the attacker) and (b) a different address on every packet
  (making it difficult for the victim to block the attack). If the attacker needs
  to receive traffic from the victim, the attacker must either (c) reveal its own
  IP address to the victim (which enables the victim to find the attacker or block
  the attack by filtering) or (d) provide a false address and also subvert network
  routing mechanisms to divert the returning packets to the attacker (which makes
  the attack more complex, more difficult, or more expensive). [R3552].'
aliases: []
related_terms:
- reference
- network
- attack-method
- entity
- attacker
- syn-flood
- address
- packet
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), a type of network-based attack method that does not require the attacking entity to receive data traffic from the attacked entity; i.e., the attacker does not need to "see" data packets sent by the victim. Example: SYN flood. Tutorial: If an attack method is blind, the attacker's packets can carry (a) a false IP source address (making it difficult for the victim to find the attacker) and (b) a different address on every packet (making it difficult for the victim to block the attack). If the attacker needs to receive traffic from the victim, the attacker must either (c) reveal its own IP address to the victim (which enables the victim to find the attacker or block the attack by filtering) or (d) provide a false address and also subvert network routing mechanisms to divert the returning packets to the attacker (which makes the attack more complex, more difficult, or more expensive). [R3552].

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A type of network-based attack method that does not require the attacking entity to receive data traffic from the attacked entity; i.e., the attacker does not need to "see" data packets sent by the victim. Example: SYN flood. Tutorial: If an attack method is blind, the attacker's packets can carry (a) a false IP source address (making it difficult for the victim to find the attacker) and (b) a different address on every packet (making it difficult for the victim to block the attack). If the attacker needs to receive traffic from the victim, the attacker must either (c) reveal its own IP address to the victim (which enables the victim to find the attacker or block the attack by filtering) or (d) provide a false address and also subvert network routing mechanisms to divert the returning packets to the attacker (which makes the attack more complex, more difficult, or more expensive). [R3552]"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [reference](reference.md)
- [network](network.md)
- [attack-method](attack-method.md)
- [entity](entity.md)
- [attacker](attacker.md)
- [syn-flood](syn-flood.md)
- [address](address.md)
- [packet](packet.md)
