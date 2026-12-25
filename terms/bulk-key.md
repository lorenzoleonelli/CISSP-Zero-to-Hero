---
term: bulk key
slug: bulk-key
summary: In a few published descriptions of hybrid encryption for SSH, Windows 2000,
  and other applications, this term refers to a symmetric key that (a) is used to
  encrypt a relatively large amount of data and (b) is itself encrypted with a public
  key.
summary_source: IETF RFC 4949
aliases: []
related_terms:
- hybrid-encryption
- secure-shell-ssh
- symmetric-key
- public-key
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (D) In a few published descriptions of hybrid encryption for SSH, Windows 2000, and other applications, this term refers to a symmetric key that (a) is used to encrypt a relatively large amount of data and (b) is itself encrypted with a public key. (Compare: bulk keying material, session key.)
>
> Example: To send a large file to Bob, Alice (a) generates a symmetric key and uses it to encrypt the file (i.e., encrypt the bulk of the information that is to be sent) and then (b) encrypts that symmetric key (the "bulk key") with Bob's public key.
>
> Deprecated Term: IDOCs SHOULD NOT use this term or definition; the term is not well-established and could be confused with the established term "bulk keying material". Instead, use "symmetric key" and carefully explain how the key is applied.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [hybrid-encryption](hybrid-encryption.md)
- [secure-shell-ssh](secure-shell-ssh.md)
- [symmetric-key](symmetric-key.md)
- [public-key](public-key.md)
