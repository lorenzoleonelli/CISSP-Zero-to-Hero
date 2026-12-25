---
term: DomainKeys Identified Mail (DKIM)
slug: domain-keys-identified-mail-dkim
summary: 'A protocol, which is being specified by the IETF working group of the same
  name, to provide data integrity and domain-level (see: DNS, domain name) data origin
  authentication for Internet mail messages.'
summary_source: IETF RFC 4949
aliases:
- DKIM
- Domain Keys Identified Mail
related_terms:
- internet-engineering-task-force-ietf
- data-integrity
- domain-name-system-dns
- domain-name
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (I) A protocol, which is being specified by the IETF working group of the same name, to provide data integrity and domain-level (see: DNS, domain name) data origin authentication for Internet mail messages. (Compare: PEM.)
>
> Tutorial: DKIM employs asymmetric cryptography to create a digital signature for an Internet email message's body and selected
>
> headers (see RFC 1822), and the signature is then carried in a header of the message. A recipient of the message can verify the signature and, thereby, authenticate the identity of the originating domain and the integrity of the signed content, by using a public key belonging to the domain. The key can be obtained from the DNS.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [internet-engineering-task-force-ietf](internet-engineering-task-force-ietf.md)
- [data-integrity](data-integrity.md)
- [domain-name-system-dns](domain-name-system-dns.md)
- [domain-name](domain-name.md)
