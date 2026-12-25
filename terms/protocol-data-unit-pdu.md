---
term: protocol data unit (PDU)
slug: protocol-data-unit-pdu
summary: 'A data packet that is defined for peer-to-peer transfers in a protocol layer.
  Tutorial: A PDU consists of two disjoint subsets of data: the SDU and the PCI.'
summary_source: IETF RFC 4949
aliases:
- PDU
related_terms:
- payment-card-industry-pci
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (N) A data packet that is defined for peer-to-peer transfers in a protocol layer.
>
> Tutorial: A PDU consists of two disjoint subsets of data: the SDU and the PCI. (Although these terms -- PDU, SDU, and PCI -- originated in the OSIRM, they are also useful and permissible in an IPS context.)
>
> - The "service data unit" (SDU) in a packet is data that the protocol transfers between peer protocol entities on behalf of the users of that layer's services. For Layers 1 through 6, the layer's users are peer protocol entities at a higher layer; for Layer 7, the users are application entities outside the scope of the OSIRM.
> - The "protocol control information" (PCI) in a packet is data that peer protocol entities exchange between themselves to control their joint operation of the layer.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [payment-card-industry-pci](payment-card-industry-pci.md)
