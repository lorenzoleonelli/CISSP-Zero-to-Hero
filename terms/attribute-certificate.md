---
term: attribute certificate
slug: attribute-certificate
manual_locked: false
summary: 'Per IETF RFC 4949, 1. (I) A digital certificate that binds a set of descriptive
  data items, other than a public key, either directly to a subject name or to the
  identifier of another certificate that is a public-key certificate. (See: capability
  token.) 2. (O) "A data structure, digitally signed by an [a]ttribute [a]uthority,
  that binds some attribute values with identification information about its holder."
  [X509] Tutorial: A public-key certificate binds a subject name to a public key value,
  along with information needed to perform certain cryptographic functions using that
  key. Other attributes of a subject, such as a security clearance, may be certified
  in a separate kind of digital certificate, called an attribute certificate. A subject
  may have multiple attribute certificates associated with its name or with each of
  its public-key certificates. An attribute certificate might be issued to a subject
  in the following situations: - Different lifetimes: When the lifetime of an attribute
  binding is shorter than that of the related public-key certificate, or when it is
  desirable not to need to revoke a subject''s public key just to revoke an attribute.
  - Different authorities: When the authority responsible for the attributes is different
  than the one that issues the public-key certificate for the subject. (There is no
  requirement that an attribute certificate be issued by the same CA that issued the
  associated public-key certificate.).'
aliases: []
related_terms:
- capability-token
- digital-certificate
- public-key
- subject
- identifier
- certificate
- public
- attribute
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949, 1. (I) A digital certificate that binds a set of descriptive data items, other than a public key, either directly to a subject name or to the identifier of another certificate that is a public-key certificate. (See: capability token.) 2. (O) "A data structure, digitally signed by an [a]ttribute [a]uthority, that binds some attribute values with identification information about its holder." [X509] Tutorial: A public-key certificate binds a subject name to a public key value, along with information needed to perform certain cryptographic functions using that key. Other attributes of a subject, such as a security clearance, may be certified in a separate kind of digital certificate, called an attribute certificate. A subject may have multiple attribute certificates associated with its name or with each of its public-key certificates. An attribute certificate might be issued to a subject in the following situations: - Different lifetimes: When the lifetime of an attribute binding is shorter than that of the related public-key certificate, or when it is desirable not to need to revoke a subject's public key just to revoke an attribute. - Different authorities: When the authority responsible for the attributes is different than the one that issues the public-key certificate for the subject. (There is no requirement that an attribute certificate be issued by the same CA that issued the associated public-key certificate.).

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949
> "1. (I) A digital certificate that binds a set of descriptive data items, other than a public key, either directly to a subject name or to the identifier of another certificate that is a public-key certificate. (See: capability token.) 2. (O) "A data structure, digitally signed by an [a]ttribute [a]uthority, that binds some attribute values with identification information about its holder." [X509] Tutorial: A public-key certificate binds a subject name to a public key value, along with information needed to perform certain cryptographic functions using that key. Other attributes of a subject, such as a security clearance, may be certified in a separate kind of digital certificate, called an attribute certificate. A subject may have multiple attribute certificates associated with its name or with each of its public-key certificates. An attribute certificate might be issued to a subject in the following situations: - Different lifetimes: When the lifetime of an attribute binding is shorter than that of the related public-key certificate, or when it is desirable not to need to revoke a subject's public key just to revoke an attribute. - Different authorities: When the authority responsible for the attributes is different than the one that issues the public-key certificate for the subject. (There is no requirement that an attribute certificate be issued by the same CA that issued the associated public-key certificate.)"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [capability-token](capability-token.md)
- [digital-certificate](digital-certificate.md)
- [public-key](public-key.md)
- [subject](subject.md)
- [identifier](identifier.md)
- [certificate](certificate.md)
- [public](public.md)
- [attribute](attribute.md)
