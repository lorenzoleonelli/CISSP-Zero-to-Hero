---
term: S-BGP
slug: s-bgp
manual_locked: false
summary: A project of BBN Technologies, sponsored by the U.S. DoD's Defense Advanced
  Research Projects Agency, to design and demonstrate an architecture to secure the
  Border Gateway Protocol (RFC 1771) and to promote deployment of that architecture
  in the Internet.
summary_source: IETF RFC 4949 (Informational / Cross-reference)
aliases:
- Secure BGP (S-BGP)
- Secure BGP
related_terms:
- architecture
- border-gateway-protocol-bgp
- bbn-technologies-corp-bbn
- request-for-comment-rfc
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "See: Secure BGP."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> A project of BBN Technologies, sponsored by the U.S. DoD's Defense Advanced Research Projects Agency, to design and demonstrate an architecture to secure the Border Gateway Protocol (RFC 1771) and to promote deployment of that architecture in the Internet.
>
> Tutorial: S-BGP incorporates three security mechanisms:
> - A PKI supports authentication of ownership of IP address blocks, autonomous system (AS) numbers, an AS's identity, and a BGP router's identity and its authorization to represent an AS. This PKI parallels and takes advantage of the Internet's existing IP address and AS number assignment system.
> - A new, optional, BGP transitive path attribute carries digital signatures (in "attestations") covering the routing information in a BGP UPDATE. These signatures along with certificates from the S-BGP PKI enable the receiver of a BGP routing UPDATE to
>
> validate the attribute and gain trust in the address prefixes and path information that it contains.
> - IPsec provides data and partial sequence integrity, and enables BGP routers to authenticate each other for exchanges of BGP control traffic.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [architecture](architecture.md)
- [border-gateway-protocol-bgp](border-gateway-protocol-bgp.md)
- [bbn-technologies-corp-bbn](bbn-technologies-corp-bbn.md)
- [request-for-comment-rfc](request-for-comment-rfc.md)
