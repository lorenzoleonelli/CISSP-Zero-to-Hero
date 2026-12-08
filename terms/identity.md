---
term: Identity
slug: identity
manual_locked: false
summary: 'Per SANS, identity is whom someone or what something is, for example, the
  name by which something is known. Per NIST CSRC (NIST SP 800-186), unique group
  element&nbsp;<span class="math-tex">\(0\)</span><em>&nbsp;</em>for which&nbsp;<span
  class="math-tex">\(x+0=x\)</span>&nbsp;for each group element&nbsp;<span class="math-tex">\(x\)</span>,
  relative to the binary group operator&nbsp;<span class="math-tex">\(+\)</span>.
  Per IETF RFC 4949 (Informational / Cross-reference), the collective aspect of a
  set of attribute values (i.e., a set of characteristics) by which a system user
  or other system entity is recognizable or known. (See: authenticate, registration.
  Compare: identifier.) Usage: An IDOC MAY apply this term to either a single entity
  or a set of entities. If an IDOC involves both meanings, the IDOC SHOULD use the
  following terms and definitions to avoid ambiguity: - "Singular identity": An identity
  that is registered for an entity that is one person or one process. - "Shared identity":
  An identity that is registered for an entity that is a set of singular entities
  (1) in which each member is authorized to assume the identity individually and (2)
  for which the registering system maintains a record of the singular entities that
  comprise the set. In this case, we would expect each member entity to be registered
  with a singular identity before becoming associated with the shared identity. -
  "Group identity": An identity that is registered for an entity (1) that is a set
  of entities (2) for which the registering system does not maintain a record of singular
  entities that comprise the set. Tutorial: When security services are based on identities,
  two properties are desirable for the set of attributes used to define identities:
  - The set should be sufficient to distinguish each entity from all other entities,
  i.e., to represent each entity uniquely. - The set should be sufficient to distinguish
  each identity from any other identities of the same entity. The second property
  is needed if a system permits an entity to register two or more concurrent identities.
  Having two or more identities for the same entity implies that the entity has two
  separate justifications for registration. In that case, the set of attributes used
  for identities must be sufficient to represent multiple identities for a single
  entity. Having two or more identities registered for the same entity is different
  from concurrently associating two different identifiers with the same identity,
  and also is different from a single identity concurrently accessing the system in
  two different roles. (See: principal, role-based access control.) When an identity
  of a user is being registered in a system, the system may require presentation of
  evidence that proves the identity''s authenticity (i.e., that the user has the right
  to claim or use the identity) and its eligibility (i.e., that the identity is qualified
  to be registered and needs to be registered). The following diagram illustrates
  how this term relates to some other terms in a PKI system: authentication information,
  identifier, identifier credential, registration, registered user, subscriber, and
  user. Relationships: === one-to-one, ==> one-to-many, <=> many-to-many. +- - - -
  - - - - - - - - - - - - - - - - - - - - - - + | PKI System | + - - - - + | +------------------+
  +-------------------------+ | | User, | | |Subscriber, i.e., | | Identity of Subscriber
  | | |i.e., one| | | Registered User, | | is system-unique | | | of the | | | is
  system-unique | | +---------------------+ | | |following| | | +--------------+ |
  | | Subscriber | | | | | | | | User''s core | | | | Identity''s | | | | +-----+
  |===| | Registration | |==>| | Registration data | | | | |human| | | | | data, i.e.,
  | | | |+-------------------+| | | | |being| | | | | an entity''s | | | || same core
  data || | | | +-----+ | | | |distinguishing|========|for all Identities || | | |
  or | | | | attribute | | | || of the same User || | | | +-----+ | | | | values |
  | +===|+-------------------+| | | | |auto-| | | | +--------------+ | | | +---------------------+
  | | | |mated| | | +------------------+ | +------------|------------+ | | |pro- |
  | | | +=======+ | | | |cess | | | +-------v----|----------------------|------------+
  | | +-----+ | | | +----------v---+ +------------v----------+ | | | or | | | |Authentication|<===>|Identifier
  of Identity | | | |+-------+| | | | Information | | is system-unique | | | || a
  set || | | +--------------+ +-----------------------+ | | || of || | | Identifier
  Credential that associates unit of | | || either|| | | Authentication Information
  with the Identifier | | |+-------+| | +------------------------------------------------+
  | + - - - - + + - - - - - - - - - - - - - - - - - - - - - - - - - -+.'
aliases: []
related_terms:
- authenticate
- registration
- identifier
- principal
- rbac
- group
- element
- accuracy
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-186)
  url: https://csrc.nist.gov/glossary/term/identity
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/identity
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4)
  url: https://csrc.nist.gov/glossary/term/identity
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-161, NISTIR 7622)
  url: https://csrc.nist.gov/glossary/term/identity
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015)
  url: https://csrc.nist.gov/glossary/term/identity
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-79-2, NIST SP 1800-12b, FIPS 201, FIPS 201-3)
  url: https://csrc.nist.gov/glossary/term/identity
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-33, NIST SP 800-27 Rev. A)
  url: https://csrc.nist.gov/glossary/term/identity
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56A Rev. 2, NIST SP 800-56B Rev. 2, NIST SP 800-56B
    Rev. 1)
  url: https://csrc.nist.gov/glossary/term/identity
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 4, NIST SP 800-57 Part 1 Rev. 5, NIST
    SP 800-57 Part 1 Rev. 3)
  url: https://csrc.nist.gov/glossary/term/identity
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 1800-17b, NIST SP 1800-17c, NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/identity
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 8149, NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/identity
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, identity is whom someone or what something is, for example, the name by which something is known. Per NIST CSRC (NIST SP 800-186), unique group element&nbsp;<span class="math-tex">\(0\)</span><em>&nbsp;</em>for which&nbsp;<span class="math-tex">\(x+0=x\)</span>&nbsp;for each group element&nbsp;<span class="math-tex">\(x\)</span>, relative to the binary group operator&nbsp;<span class="math-tex">\(+\)</span>. Per IETF RFC 4949 (Informational / Cross-reference), the collective aspect of a set of attribute values (i.e., a set of characteristics) by which a system user or other system entity is recognizable or known. (See: authenticate, registration. Compare: identifier.) Usage: An IDOC MAY apply this term to either a single entity or a set of entities. If an IDOC involves both meanings, the IDOC SHOULD use the following terms and definitions to avoid ambiguity: - "Singular identity": An identity that is registered for an entity that is one person or one process. - "Shared identity": An identity that is registered for an entity that is a set of singular entities (1) in which each member is authorized to assume the identity individually and (2) for which the registering system maintains a record of the singular entities that comprise the set. In this case, we would expect each member entity to be registered with a singular identity before becoming associated with the shared identity. - "Group identity": An identity that is registered for an entity (1) that is a set of entities (2) for which the registering system does not maintain a record of singular entities that comprise the set. Tutorial: When security services are based on identities, two properties are desirable for the set of attributes used to define identities: - The set should be sufficient to distinguish each entity from all other entities, i.e., to represent each entity uniquely. - The set should be sufficient to distinguish each identity from any other identities of the same entity. The second property is needed if a system permits an entity to register two or more concurrent identities. Having two or more identities for the same entity implies that the entity has two separate justifications for registration. In that case, the set of attributes used for identities must be sufficient to represent multiple identities for a single entity. Having two or more identities registered for the same entity is different from concurrently associating two different identifiers with the same identity, and also is different from a single identity concurrently accessing the system in two different roles. (See: principal, role-based access control.) When an identity of a user is being registered in a system, the system may require presentation of evidence that proves the identity's authenticity (i.e., that the user has the right to claim or use the identity) and its eligibility (i.e., that the identity is qualified to be registered and needs to be registered). The following diagram illustrates how this term relates to some other terms in a PKI system: authentication information, identifier, identifier credential, registration, registered user, subscriber, and user. Relationships: === one-to-one, ==> one-to-many, <=> many-to-many. +- - - - - - - - - - - - - - - - - - - - - - - - - - + | PKI System | + - - - - + | +------------------+ +-------------------------+ | | User, | | |Subscriber, i.e., | | Identity of Subscriber | | |i.e., one| | | Registered User, | | is system-unique | | | of the | | | is system-unique | | +---------------------+ | | |following| | | +--------------+ | | | Subscriber | | | | | | | | User's core | | | | Identity's | | | | +-----+ |===| | Registration | |==>| | Registration data | | | | |human| | | | | data, i.e., | | | |+-------------------+| | | | |being| | | | | an entity's | | | || same core data || | | | +-----+ | | | |distinguishing|========|for all Identities || | | | or | | | | attribute | | | || of the same User || | | | +-----+ | | | | values | | +===|+-------------------+| | | | |auto-| | | | +--------------+ | | | +---------------------+ | | | |mated| | | +------------------+ | +------------|------------+ | | |pro- | | | | +=======+ | | | |cess | | | +-------v----|----------------------|------------+ | | +-----+ | | | +----------v---+ +------------v----------+ | | | or | | | |Authentication|<===>|Identifier of Identity | | | |+-------+| | | | Information | | is system-unique | | | || a set || | | +--------------+ +-----------------------+ | | || of || | | Identifier Credential that associates unit of | | || either|| | | Authentication Information with the Identifier | | |+-------+| | +------------------------------------------------+ | + - - - - + + - - - - - - - - - - - - - - - - - - - - - - - - - -+.

## Authoritative Sources
### SANS — SANS Glossary
> "Identity is whom someone or what something is, for example, the name by which something is known."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### NIST CSRC — NIST CSRC (NIST SP 800-186)
> "Unique group element&nbsp;<span class="math-tex">\(0\)</span><em>&nbsp;</em>for which&nbsp;<span class="math-tex">\(x+0=x\)</span>&nbsp;for each group element&nbsp;<span class="math-tex">\(x\)</span>, relative to the binary group operator&nbsp;<span class="math-tex">\(+\)</span>."
> Link: https://csrc.nist.gov/glossary/term/identity

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "The unique representation of a subject engaged in an online transaction. A digital identity is always unique in the context of a digital service, but does not necessarily need to uniquely identify the subject in all contexts. In other words, accessing a digital service may not mean that the subject’s real-life identity is known."
> Link: https://csrc.nist.gov/glossary/term/identity

### NIST CSRC — NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4)
> "An attribute or set of attributes that uniquely describes a subject within a given context."
> Link: https://csrc.nist.gov/glossary/term/identity

### NIST CSRC — NIST CSRC (NIST SP 800-161, NISTIR 7622)
> "The set of attribute values (i.e., characteristics) by which an entity is recognizable and that, within the scope of an identity manager’s responsibility, is sufficient to distinguish that entity from any other entity."
> Link: https://csrc.nist.gov/glossary/term/identity

### NIST CSRC — NIST CSRC (CNSSI 4009-2015)
> "The set of physical and behavioral characteristics by which an individual is uniquely recognizable. Note: This also encompasses non-person entities (NPEs)."
> Link: https://csrc.nist.gov/glossary/term/identity

### NIST CSRC — NIST CSRC (NIST SP 800-79-2, NIST SP 1800-12b, FIPS 201, FIPS 201-3)
> "The set of physical and behavioral characteristics by which an individual is uniquely recognizable."
> Link: https://csrc.nist.gov/glossary/term/identity

### NIST CSRC — NIST CSRC (NIST SP 800-33, NIST SP 800-27 Rev. A)
> "Information that is unique within a security domain and which is recognized as denoting a particular entity within that domain."
> Link: https://csrc.nist.gov/glossary/term/identity

### NIST CSRC — NIST CSRC (NIST SP 800-56A Rev. 2, NIST SP 800-56B Rev. 2, NIST SP 800-56B Rev. 1)
> "The bit string denoting the identifier associated with an entity."
> Link: https://csrc.nist.gov/glossary/term/identity

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 4, NIST SP 800-57 Part 1 Rev. 5, NIST SP 800-57 Part 1 Rev. 3)
> "The distinguishing character or personality of an entity."
> Link: https://csrc.nist.gov/glossary/term/identity

### NIST CSRC — NIST CSRC (NIST SP 1800-17b, NIST SP 1800-17c, NIST SP 800-63-3)
> "An attribute or set of attributes that uniquely describe a subject within a given context."
> Link: https://csrc.nist.gov/glossary/term/identity

### NIST CSRC — NIST CSRC (NISTIR 8149, NIST SP 800-63-2)
> "A set of attributes that uniquely describe a person within a given context."
> Link: https://csrc.nist.gov/glossary/term/identity

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "The collective aspect of a set of attribute values (i.e., a set of characteristics) by which a system user or other system entity is recognizable or known. (See: authenticate, registration. Compare: identifier.) Usage: An IDOC MAY apply this term to either a single entity or a set of entities. If an IDOC involves both meanings, the IDOC SHOULD use the following terms and definitions to avoid ambiguity: - "Singular identity": An identity that is registered for an entity that is one person or one process. - "Shared identity": An identity that is registered for an entity that is a set of singular entities (1) in which each member is authorized to assume the identity individually and (2) for which the registering system maintains a record of the singular entities that comprise the set. In this case, we would expect each member entity to be registered with a singular identity before becoming associated with the shared identity. - "Group identity": An identity that is registered for an entity (1) that is a set of entities (2) for which the registering system does not maintain a record of singular entities that comprise the set. Tutorial: When security services are based on identities, two properties are desirable for the set of attributes used to define identities: - The set should be sufficient to distinguish each entity from all other entities, i.e., to represent each entity uniquely. - The set should be sufficient to distinguish each identity from any other identities of the same entity. The second property is needed if a system permits an entity to register two or more concurrent identities. Having two or more identities for the same entity implies that the entity has two separate justifications for registration. In that case, the set of attributes used for identities must be sufficient to represent multiple identities for a single entity. Having two or more identities registered for the same entity is different from concurrently associating two different identifiers with the same identity, and also is different from a single identity concurrently accessing the system in two different roles. (See: principal, role-based access control.) When an identity of a user is being registered in a system, the system may require presentation of evidence that proves the identity's authenticity (i.e., that the user has the right to claim or use the identity) and its eligibility (i.e., that the identity is qualified to be registered and needs to be registered). The following diagram illustrates how this term relates to some other terms in a PKI system: authentication information, identifier, identifier credential, registration, registered user, subscriber, and user. Relationships: === one-to-one, ==> one-to-many, <=> many-to-many. +- - - - - - - - - - - - - - - - - - - - - - - - - - + | PKI System | + - - - - + | +------------------+ +-------------------------+ | | User, | | |Subscriber, i.e., | | Identity of Subscriber | | |i.e., one| | | Registered User, | | is system-unique | | | of the | | | is system-unique | | +---------------------+ | | |following| | | +--------------+ | | | Subscriber | | | | | | | | User's core | | | | Identity's | | | | +-----+ |===| | Registration | |==>| | Registration data | | | | |human| | | | | data, i.e., | | | |+-------------------+| | | | |being| | | | | an entity's | | | || same core data || | | | +-----+ | | | |distinguishing|========|for all Identities || | | | or | | | | attribute | | | || of the same User || | | | +-----+ | | | | values | | +===|+-------------------+| | | | |auto-| | | | +--------------+ | | | +---------------------+ | | | |mated| | | +------------------+ | +------------|------------+ | | |pro- | | | | +=======+ | | | |cess | | | +-------v----|----------------------|------------+ | | +-----+ | | | +----------v---+ +------------v----------+ | | | or | | | |Authentication|<===>|Identifier of Identity | | | |+-------+| | | | Information | | is system-unique | | | || a set || | | +--------------+ +-----------------------+ | | || of || | | Identifier Credential that associates unit of | | || either|| | | Authentication Information with the Identifier | | |+-------+| | +------------------------------------------------+ | + - - - - + + - - - - - - - - - - - - - - - - - - - - - - - - - -+"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [authenticate](authenticate.md)
- [registration](registration.md)
- [identifier](identifier.md)
- [principal](principal.md)
- [rbac](rbac.md)
- [group](group.md)
- [element](element.md)
- [accuracy](accuracy.md)
