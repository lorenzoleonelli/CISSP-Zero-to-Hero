---
term: Smurf Attack
slug: smurf-attack
summary: 'A denial-of-service attack that uses IP broadcast addressing to send ICMP
  ping packets with the intent of flooding a system. Deprecated Term: It is likely
  that other cultures use different metaphors for this concept. Therefore, to avoid
  international misunderstanding, IDOCs SHOULD NOT use this term.'
summary_source: IETF RFC 4949
aliases: []
related_terms:
- denial-of-service
- broadcast
- internet-control-message-protocol-icmp
- flooding
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (D) /slang/ A denial-of-service attack that uses IP broadcast addressing to send ICMP ping packets with the intent of flooding a system. (See: fraggle attack, ICMP flood.)
>
> Deprecated Term: It is likely that other cultures use different metaphors for this concept. Therefore, to avoid international misunderstanding, IDOCs SHOULD NOT use this term.
>
> Derivation: The Smurfs are a fictional race of small, blue creatures that were created by a cartoonist. Perhaps the inventor of this attack thought that a swarm of ping packets resembled a gang of smurfs. (See: Deprecated Usage under "Green Book".)
>
> Tutorial: The attacker sends ICMP echo request ("ping") packets that appear to originate not from the attacker's own IP address, but from the address of the host or router that is the target of the attack. Each packet is addressed to an IP broadcast address, e.g., to all IP addresses in a given network. Thus, each echo request that is sent by the attacker results in many echo responses being sent to the target address. This attack can disrupt service at a particular host, at the hosts that depend on a particular router, or in an entire network.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [denial-of-service](denial-of-service.md)
- [broadcast](broadcast.md)
- [internet-control-message-protocol-icmp](internet-control-message-protocol-icmp.md)
- [flooding](flooding.md)
