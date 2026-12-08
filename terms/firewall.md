---
term: Firewall
slug: firewall
manual_locked: false
summary: 'Per SANS, a logical or physical discontinuity in a network to prevent unauthorized
  access to data or resources. Per CISA, a network security device or software that
  monitors and controls incoming and outgoing traffic based on predefined security
  rules, acting as a barrier between trusted and untrusted networks. Per NIST CSRC
  (NIST SP 800-82 Rev. 2), an inter-network connection device that restricts data
  communication traffic between two connected networks. A firewall may be either an
  application installed on a general-purpose computer or a dedicated platform (appliance),
  which forwards or rejects/drops packets on a network. Typically firewalls are used
  to define zone borders. Firewalls generally have rules restricting which ports are
  open. Per IETF RFC 4949, 1. (I) An internetwork gateway that restricts data communication
  traffic to and from one of the connected networks (the one said to be "inside" the
  firewall) and thus protects that network''s system resources against threats from
  the other network (the one that is said to be "outside" the firewall). (See: guard,
  security gateway.) 2. (O) A device or system that controls the flow of traffic between
  networks using differing security postures. [SP41] Tutorial: A firewall typically
  protects a smaller, secure network (such as a corporate LAN, or even just one host)
  from a larger network (such as the Internet). The firewall is installed at the point
  where the networks connect, and the firewall applies policy rules to control traffic
  that flows in and out of the protected network. A firewall is not always a single
  computer. For example, a firewall may consist of a pair of filtering routers and
  one or more proxy servers running on one or more bastion hosts, all connected to
  a small, dedicated LAN (see: buffer zone) between the two routers. The external
  router blocks attacks that use IP to break security (IP address spoofing, source
  routing, packet fragments), while proxy servers block attacks that would exploit
  a vulnerability in a higher-layer protocol or service. The internal router blocks
  traffic from leaving the protected network except through the proxy servers. The
  difficult part is defining criteria by which packets are denied passage through
  the firewall, because a firewall not only needs to keep unauthorized traffic (i.e.,
  intruders) out, but usually also needs to let authorized traffic pass both in and
  out.'
aliases: []
related_terms:
- guard
- security-gateway
- network
- unauthorized-access
- negative-control-security
- device
- software
- controls
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: CISA
  ref: CISA Glossary
  url: https://www.cisa.gov/
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-82 Rev. 2)
  url: https://csrc.nist.gov/glossary/term/firewall
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, NIST SP 800-12 Rev. 1, NISTIR 7621 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/firewall
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-32)
  url: https://csrc.nist.gov/glossary/term/firewall
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-82 Rev. 2, NIST SP 800-82r3)
  url: https://csrc.nist.gov/glossary/term/firewall
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-152, NIST SP 1800-27B, NIST SP 1800-27C)
  url: https://csrc.nist.gov/glossary/term/firewall
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-41 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/firewall
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-47)
  url: https://csrc.nist.gov/glossary/term/firewall
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-35)
  url: https://csrc.nist.gov/glossary/term/firewall
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 7316)
  url: https://csrc.nist.gov/glossary/term/firewall
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, a logical or physical discontinuity in a network to prevent unauthorized access to data or resources. Per CISA, a network security device or software that monitors and controls incoming and outgoing traffic based on predefined security rules, acting as a barrier between trusted and untrusted networks. Per NIST CSRC (NIST SP 800-82 Rev. 2), an inter-network connection device that restricts data communication traffic between two connected networks. A firewall may be either an application installed on a general-purpose computer or a dedicated platform (appliance), which forwards or rejects/drops packets on a network. Typically firewalls are used to define zone borders. Firewalls generally have rules restricting which ports are open. Per IETF RFC 4949, 1. (I) An internetwork gateway that restricts data communication traffic to and from one of the connected networks (the one said to be "inside" the firewall) and thus protects that network's system resources against threats from the other network (the one that is said to be "outside" the firewall). (See: guard, security gateway.) 2. (O) A device or system that controls the flow of traffic between networks using differing security postures. [SP41] Tutorial: A firewall typically protects a smaller, secure network (such as a corporate LAN, or even just one host) from a larger network (such as the Internet). The firewall is installed at the point where the networks connect, and the firewall applies policy rules to control traffic that flows in and out of the protected network. A firewall is not always a single computer. For example, a firewall may consist of a pair of filtering routers and one or more proxy servers running on one or more bastion hosts, all connected to a small, dedicated LAN (see: buffer zone) between the two routers. The external router blocks attacks that use IP to break security (IP address spoofing, source routing, packet fragments), while proxy servers block attacks that would exploit a vulnerability in a higher-layer protocol or service. The internal router blocks traffic from leaving the protected network except through the proxy servers. The difficult part is defining criteria by which packets are denied passage through the firewall, because a firewall not only needs to keep unauthorized traffic (i.e., intruders) out, but usually also needs to let authorized traffic pass both in and out.

## Authoritative Sources
### SANS — SANS Glossary
> "A logical or physical discontinuity in a network to prevent unauthorized access to data or resources."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### CISA — CISA Glossary
> "A network security device or software that monitors and controls incoming and outgoing traffic based on predefined security rules, acting as a barrier between trusted and untrusted networks."
> Link: https://www.cisa.gov/

### NIST CSRC — NIST CSRC (NIST SP 800-82 Rev. 2)
> "An inter-network connection device that restricts data communication traffic between two connected networks. A firewall may be either an application installed on a general-purpose computer or a dedicated platform (appliance), which forwards or rejects/drops packets on a network. Typically firewalls are used to define zone borders. Firewalls generally have rules restricting which ports are open."
> Link: https://csrc.nist.gov/glossary/term/firewall

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, NIST SP 800-12 Rev. 1, NISTIR 7621 Rev. 1)
> "A gateway that limits access between networks in accordance with local security policy."
> Link: https://csrc.nist.gov/glossary/term/firewall

### NIST CSRC — NIST CSRC (NIST SP 800-32)
> "Gateway that limits access between networks in accordance with local security policy."
> Link: https://csrc.nist.gov/glossary/term/firewall

### NIST CSRC — NIST CSRC (NIST SP 800-82 Rev. 2, NIST SP 800-82r3)
> "An inter-network gateway that restricts data communication traffic to and from one of the connected networks (the one said to be “inside” the firewall) and thus protects that network’s system resources against threats from the other network (the one that is said to be “outside” the firewall)."
> Link: https://csrc.nist.gov/glossary/term/firewall

### NIST CSRC — NIST CSRC (NIST SP 800-152, NIST SP 1800-27B, NIST SP 1800-27C)
> "A part of a computer system or network that is designed to block unauthorized access while permitting outward communication."
> Link: https://csrc.nist.gov/glossary/term/firewall

### NIST CSRC — NIST CSRC (NIST SP 800-41 Rev. 1)
> "A device or program that controls the flow of network traffic between networks or hosts that employ differing security postures."
> Link: https://csrc.nist.gov/glossary/term/firewall

### NIST CSRC — NIST CSRC (NIST SP 800-47)
> "A system designed to prevent unauthorized access to or from a private network. Firewalls can be implemented in both hardware and software, or a combination of both."
> Link: https://csrc.nist.gov/glossary/term/firewall

### NIST CSRC — NIST CSRC (NIST SP 800-35)
> "A firewall is a device that has a network protection application installed to safeguard the network from intentional or unintentional intrusion. A firewall sits at the junction point or gateway between the two networks, usually a private network and a public network such as the Internet. The term “firewall” is derived from the process in which, by segmenting a network into different physical subnetworks, the firewalls limit damage that could spread from one subnet to another, acting in the same manner as fire doors or firewalls in automobiles."
> Link: https://csrc.nist.gov/glossary/term/firewall

### NIST CSRC — NIST CSRC (NISTIR 7316)
> "A system designed to prevent unauthorized accesses to or from a private network. Often used to prevent Internet users from accessing private networks connected to the Internet."
> Link: https://csrc.nist.gov/glossary/term/firewall

### IETF RFC 4949 — IETF RFC 4949
> "1. (I) An internetwork gateway that restricts data communication traffic to and from one of the connected networks (the one said to be "inside" the firewall) and thus protects that network's system resources against threats from the other network (the one that is said to be "outside" the firewall). (See: guard, security gateway.) 2. (O) A device or system that controls the flow of traffic between networks using differing security postures. [SP41] Tutorial: A firewall typically protects a smaller, secure network (such as a corporate LAN, or even just one host) from a larger network (such as the Internet). The firewall is installed at the point where the networks connect, and the firewall applies policy rules to control traffic that flows in and out of the protected network. A firewall is not always a single computer. For example, a firewall may consist of a pair of filtering routers and one or more proxy servers running on one or more bastion hosts, all connected to a small, dedicated LAN (see: buffer zone) between the two routers. The external router blocks attacks that use IP to break security (IP address spoofing, source routing, packet fragments), while proxy servers block attacks that would exploit a vulnerability in a higher-layer protocol or service. The internal router blocks traffic from leaving the protected network except through the proxy servers. The difficult part is defining criteria by which packets are denied passage through the firewall, because a firewall not only needs to keep unauthorized traffic (i.e., intruders) out, but usually also needs to let authorized traffic pass both in and out."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [guard](guard.md)
- [security-gateway](security-gateway.md)
- [network](network.md)
- [unauthorized-access](unauthorized-access.md)
- [negative-control-security](negative-control-security.md)
- [device](device.md)
- [software](software.md)
- [controls](controls.md)
