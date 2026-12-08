---
term: bulk key
slug: bulk-key
manual_locked: false
summary: 'Per IETF RFC 4949 (Deprecated usage), in a few published descriptions of
  hybrid encryption for SSH, Windows 2000, and other applications, this term refers
  to a symmetric key that (a) is used to encrypt a relatively large amount of data
  and (b) is itself encrypted with a public key. (Compare: bulk keying material, session
  key.) Example: To send a large file to Bob, Alice (a) generates a symmetric key
  and uses it to encrypt the file (i.e., encrypt the bulk of the information that
  is to be sent) and then (b) encrypts that symmetric key (the "bulk key") with Bob''s
  public key. Deprecated Term: IDOCs SHOULD NOT use this term or definition; the term
  is not well-established and could be confused with the established term "bulk keying
  material". Instead, use "symmetric key" and carefully explain how the key is applied.'
aliases: []
related_terms:
- bulk-keying-material
- session-key
- deprecated
- hybrid-encryption
- symmetric-key
- encrypt
- public-key
- information
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Deprecated usage)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Deprecated usage), in a few published descriptions of hybrid encryption for SSH, Windows 2000, and other applications, this term refers to a symmetric key that (a) is used to encrypt a relatively large amount of data and (b) is itself encrypted with a public key. (Compare: bulk keying material, session key.) Example: To send a large file to Bob, Alice (a) generates a symmetric key and uses it to encrypt the file (i.e., encrypt the bulk of the information that is to be sent) and then (b) encrypts that symmetric key (the "bulk key") with Bob's public key. Deprecated Term: IDOCs SHOULD NOT use this term or definition; the term is not well-established and could be confused with the established term "bulk keying material". Instead, use "symmetric key" and carefully explain how the key is applied.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Deprecated usage)
> "In a few published descriptions of hybrid encryption for SSH, Windows 2000, and other applications, this term refers to a symmetric key that (a) is used to encrypt a relatively large amount of data and (b) is itself encrypted with a public key. (Compare: bulk keying material, session key.) Example: To send a large file to Bob, Alice (a) generates a symmetric key and uses it to encrypt the file (i.e., encrypt the bulk of the information that is to be sent) and then (b) encrypts that symmetric key (the "bulk key") with Bob's public key. Deprecated Term: IDOCs SHOULD NOT use this term or definition; the term is not well-established and could be confused with the established term "bulk keying material". Instead, use "symmetric key" and carefully explain how the key is applied."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [bulk-keying-material](bulk-keying-material.md)
- [session-key](session-key.md)
- [deprecated](deprecated.md)
- [hybrid-encryption](hybrid-encryption.md)
- [symmetric-key](symmetric-key.md)
- [encrypt](encrypt.md)
- [public-key](public-key.md)
- [information](information.md)
