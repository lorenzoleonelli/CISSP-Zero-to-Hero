---
term: onion routing
slug: onion-routing
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), a system that can be
  used to provide both (a) data confidentiality and (b) traffic-flow confidentiality
  for network packets, and also provide (c) anonymity for the source of the packets.
  Tutorial: The source, instead of sending a packet directly to the intended destination,
  sends it to an "onion routing proxy" that builds an anonymous connection through
  several other "onion routers" to the destination. The proxy defines a route through
  the "onion routing network" by encapsulating the original payload in a layered data
  packet called an "onion", in which each layer defines the next hop in the route
  and each layer is also encrypted. Along the route, each onion router that receives
  the onion peels off one layer; decrypts that layer and reads from it the address
  of the next onion router on the route; pads the remaining onion to some constant
  size; and sends the padded onion to that next router.'
aliases: []
related_terms:
- reference
- backup
- data-confidentiality
- traffic-flow-confidentiality-tfc
- network
- anonymity
- packet
- proxy
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), a system that can be used to provide both (a) data confidentiality and (b) traffic-flow confidentiality for network packets, and also provide (c) anonymity for the source of the packets. Tutorial: The source, instead of sending a packet directly to the intended destination, sends it to an "onion routing proxy" that builds an anonymous connection through several other "onion routers" to the destination. The proxy defines a route through the "onion routing network" by encapsulating the original payload in a layered data packet called an "onion", in which each layer defines the next hop in the route and each layer is also encrypted. Along the route, each onion router that receives the onion peels off one layer; decrypts that layer and reads from it the address of the next onion router on the route; pads the remaining onion to some constant size; and sends the padded onion to that next router.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A system that can be used to provide both (a) data confidentiality and (b) traffic-flow confidentiality for network packets, and also provide (c) anonymity for the source of the packets. Tutorial: The source, instead of sending a packet directly to the intended destination, sends it to an "onion routing proxy" that builds an anonymous connection through several other "onion routers" to the destination. The proxy defines a route through the "onion routing network" by encapsulating the original payload in a layered data packet called an "onion", in which each layer defines the next hop in the route and each layer is also encrypted. Along the route, each onion router that receives the onion peels off one layer; decrypts that layer and reads from it the address of the next onion router on the route; pads the remaining onion to some constant size; and sends the padded onion to that next router."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [reference](reference.md)
- [backup](backup.md)
- [data-confidentiality](data-confidentiality.md)
- [traffic-flow-confidentiality-tfc](traffic-flow-confidentiality-tfc.md)
- [network](network.md)
- [anonymity](anonymity.md)
- [packet](packet.md)
- [proxy](proxy.md)
