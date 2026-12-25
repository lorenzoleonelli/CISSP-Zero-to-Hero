---
term: Authentication Header (AH)
slug: authentication-header-ah
summary: An Internet protocol [R2402, R4302] designed to provide connectionless data
  integrity service and connectionless data origin authentication service for IP datagrams,
  and (optionally) to provide partial sequence integrity and protection against replay
  attacks.
summary_source: IETF RFC 4949
aliases:
- AH
related_terms:
- internet-protocol-ip
- data-integrity
- datagram
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/authentication_header
---

### IETF RFC 4949 — IETF RFC 4949
> (I) An Internet protocol [R2402, R4302] designed to provide connectionless data integrity service and connectionless data origin authentication service for IP datagrams, and (optionally) to provide partial sequence integrity and protection against replay attacks. (See: IPsec. Compare: ESP.)
>
> Tutorial: Replay protection may be selected by the receiver when a security association is established. AH authenticates the upper- layer PDU that is carried as an IP SDU, and also authenticates as much of the IP PCI (i.e., the IP header) as possible. However, some IP header fields may change in transit, and the value of these fields, when the packet arrives at the receiver, may not be predictable by the sender. Thus, the values of such fields cannot be protected end-to-end by AH; protection of the IP header by AH is only partial when such fields are present.
>
> AH may be used alone, or in combination with the ESP, or in a nested fashion with tunneling. Security services can be provided between a pair of communicating hosts, between a pair of communicating security gateways, or between a host and a gateway. ESP can provide nearly the same security services as AH, and ESP can also provide data confidentiality service. The main difference between authentication services provided by ESP and AH is the extent of the coverage; ESP does not protect IP header fields unless they are encapsulated by AH.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### NIST CSRC — NIST CSRC (NIST SP 800-77 Rev. 1)
> A deprecated IPsec security protocol that provides integrity protection (but not confidentiality) for packet headers and data.
> Link: https://csrc.nist.gov/glossary/term/authentication_header

## Related Terms
- [internet-protocol-ip](internet-protocol-ip.md)
- [data-integrity](data-integrity.md)
- [datagram](datagram.md)
