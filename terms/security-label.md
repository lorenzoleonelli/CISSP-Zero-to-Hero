---
term: security label
slug: security-label
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), an item of meta-data
  that designates the value of one or more security-relevant attributes (e.g., security
  level) of a system resource. (See: [R1457]. Compare: security marking.) Deprecated
  usage: To avoid confusion, IDOCs SHOULD NOT use "security label" for "security marking",
  or vice versa, even though that is commonly done (including in some national and
  international standards that should know better). Tutorial: Humans and automated
  security mechanisms use a security label of a system resource to determine, according
  to applicable security policy, how to control access to the resource (and they affix
  appropriate, matching security markings to physical instances of the resource).
  Security labels are most often used to support data confidentiality policy, and
  sometimes used to support data integrity policy. As explained in [R1457], the form
  that is taken by security labels of a protocol''s packets varies depending on the
  OSIRM layer in which the protocol operates. Like meta-data generally, a security
  label of a data packet may be either explicit (e.g., IPSO) or implicit (e.g., Alice
  treats all messages received from Bob as being labeled "Not For Public Release").
  In a connectionless protocol, every packet might have an explicit label; but in
  a connection-oriented protocol, all packets might have the same implicit label that
  is determined at the time the connection is established. Both classified and unclassified
  system resources may require a security label. (See: FOUO.).'
aliases: []
related_terms:
- security-marking
- for-official-use-only-fouo
- reference
- meta-data
- value
- negative-control-security
- security-level
- system-resource
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), an item of meta-data that designates the value of one or more security-relevant attributes (e.g., security level) of a system resource. (See: [R1457]. Compare: security marking.) Deprecated usage: To avoid confusion, IDOCs SHOULD NOT use "security label" for "security marking", or vice versa, even though that is commonly done (including in some national and international standards that should know better). Tutorial: Humans and automated security mechanisms use a security label of a system resource to determine, according to applicable security policy, how to control access to the resource (and they affix appropriate, matching security markings to physical instances of the resource). Security labels are most often used to support data confidentiality policy, and sometimes used to support data integrity policy. As explained in [R1457], the form that is taken by security labels of a protocol's packets varies depending on the OSIRM layer in which the protocol operates. Like meta-data generally, a security label of a data packet may be either explicit (e.g., IPSO) or implicit (e.g., Alice treats all messages received from Bob as being labeled "Not For Public Release"). In a connectionless protocol, every packet might have an explicit label; but in a connection-oriented protocol, all packets might have the same implicit label that is determined at the time the connection is established. Both classified and unclassified system resources may require a security label. (See: FOUO.).

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "An item of meta-data that designates the value of one or more security-relevant attributes (e.g., security level) of a system resource. (See: [R1457]. Compare: security marking.) Deprecated usage: To avoid confusion, IDOCs SHOULD NOT use "security label" for "security marking", or vice versa, even though that is commonly done (including in some national and international standards that should know better). Tutorial: Humans and automated security mechanisms use a security label of a system resource to determine, according to applicable security policy, how to control access to the resource (and they affix appropriate, matching security markings to physical instances of the resource). Security labels are most often used to support data confidentiality policy, and sometimes used to support data integrity policy. As explained in [R1457], the form that is taken by security labels of a protocol's packets varies depending on the OSIRM layer in which the protocol operates. Like meta-data generally, a security label of a data packet may be either explicit (e.g., IPSO) or implicit (e.g., Alice treats all messages received from Bob as being labeled "Not For Public Release"). In a connectionless protocol, every packet might have an explicit label; but in a connection-oriented protocol, all packets might have the same implicit label that is determined at the time the connection is established. Both classified and unclassified system resources may require a security label. (See: FOUO.)"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [security-marking](security-marking.md)
- [for-official-use-only-fouo](for-official-use-only-fouo.md)
- [reference](reference.md)
- [meta-data](meta-data.md)
- [value](value.md)
- [negative-control-security](negative-control-security.md)
- [security-level](security-level.md)
- [system-resource](system-resource.md)
