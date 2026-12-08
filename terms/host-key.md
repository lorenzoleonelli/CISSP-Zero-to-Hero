---
term: Host Key
slug: host-key
manual_locked: false
summary: Per NIST CSRC (NISTIR 7966), a public key used for authenticating a host
  in the SSH protocol to hosts that want to communicate with it (each host also generally
  has its own private host key). Some hosts may have more than one host key (e.g.,
  one for each algorithm). Host keys are used for authenticating hosts (machines)
  themselves, not users or accounts, whereas identity keys and authorized keys relate
  to authenticating users/accounts and authorizing access to accounts on hosts.
aliases: []
related_terms:
- public-key
- protocol
- algorithm
- identity
- authorized
- access
review_status: sourced_draft
review_reasons: []
sources:
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 7966)
  url: https://csrc.nist.gov/glossary/term/host_key
---

## Summary
Per NIST CSRC (NISTIR 7966), a public key used for authenticating a host in the SSH protocol to hosts that want to communicate with it (each host also generally has its own private host key). Some hosts may have more than one host key (e.g., one for each algorithm). Host keys are used for authenticating hosts (machines) themselves, not users or accounts, whereas identity keys and authorized keys relate to authenticating users/accounts and authorizing access to accounts on hosts.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NISTIR 7966)
> "A public key used for authenticating a host in the SSH protocol to hosts that want to communicate with it (each host also generally has its own private host key). Some hosts may have more than one host key (e.g., one for each algorithm). Host keys are used for authenticating hosts (machines) themselves, not users or accounts, whereas identity keys and authorized keys relate to authenticating users/accounts and authorizing access to accounts on hosts."
> Link: https://csrc.nist.gov/glossary/term/host_key

## Related Terms
- [public-key](public-key.md)
- [protocol](protocol.md)
- [algorithm](algorithm.md)
- [identity](identity.md)
- [authorized](authorized.md)
- [access](access.md)
