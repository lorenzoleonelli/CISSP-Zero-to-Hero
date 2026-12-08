---
term: role-based access control (RBAC)
slug: role-based-access-control-rbac
manual_locked: false
summary: 'Per NIST CSRC (CNSSI 4009-2015, NIST SP 800-53 Rev. 4), access control based
  on user roles (i.e., a collection of access authorizations a user receives based
  on an explicit or implicit assumption of a given role). Role permissions may be
  inherited through a role hierarchy and typically reflect the permissions needed
  to perform defined functions within an organization. A given role may apply to a
  single individual or to several individuals. Per IETF RFC 4949 (Informational /
  Cross-reference), a form of identity-based access control wherein the system entities
  that are identified and controlled are functional positions in an organization or
  process. [Sand] (See: authorization, constraint, identity, principal, role.) Tutorial:
  Administrators assign permissions to roles as needed to perform functions in the
  system. Administrators separately assign user identities to roles. When a user accesses
  the system in an identity (for which the user has been registered) and initiates
  a session using a role (to which the user has been assigned), then the permissions
  that have been assigned to the role are available to be exercised by the user. The
  following diagram shows that role-based access control involves five different relationships:
  (a) administrators assign identities to roles, (b) administrators assign permissions
  to roles, (c) administrators assign roles to roles, (d) users select identities
  in sessions, and (e) users select roles in sessions. Security policies may define
  constraints on these assignments and selections. (c) Permission Inheritance Assignments
  (i.e., Role Hierarchy) [Constraints] +=====+ | | (a) Identity v v (b) Permission
  +----------+ Assignments +-------+ Assignments +----------+ |Identities|<=============>|
  Roles |<=============>|Permissions| +----------+ [Constraints] +-------+ [Constraints]
  +----------+ | | ^ ^ | | +-----------+ | | +---------------------+ | | | +-------+
  | | | | Legend | | +====>|Session|=====+ | | | | | +-------+ | | | One-to-One |
  | |... | | | =================== | | | +-------+ | | | | +========>|Session|=========+
  | One-to-Many | (d) Identity | +-------+ | (e) Role | ==================> | Selections
  | | Selections | | [Constraints]| Access |[Constraints] | Many-to-Many | | Sessions
  | | <=================> | +-----------+ +---------------------+.'
aliases:
- role-based access control
- RBAC
related_terms:
- authorization
- constraint
- identity
- principal
- role
- access-control
- collection
- access
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, NIST SP 800-53 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/role_based_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-95)
  url: https://csrc.nist.gov/glossary/term/role_based_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-16)
  url: https://csrc.nist.gov/glossary/term/role_based_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-53 Rev. 5)
  url: https://csrc.nist.gov/glossary/term/role_based_access_control
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, NIST SP 800-53 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/role_based_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-95)
  url: https://csrc.nist.gov/glossary/term/role_based_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-16)
  url: https://csrc.nist.gov/glossary/term/role_based_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-53 Rev. 5)
  url: https://csrc.nist.gov/glossary/term/role_based_access_control
---

## Summary
Per NIST CSRC (CNSSI 4009-2015, NIST SP 800-53 Rev. 4), access control based on user roles (i.e., a collection of access authorizations a user receives based on an explicit or implicit assumption of a given role). Role permissions may be inherited through a role hierarchy and typically reflect the permissions needed to perform defined functions within an organization. A given role may apply to a single individual or to several individuals. Per IETF RFC 4949 (Informational / Cross-reference), a form of identity-based access control wherein the system entities that are identified and controlled are functional positions in an organization or process. [Sand] (See: authorization, constraint, identity, principal, role.) Tutorial: Administrators assign permissions to roles as needed to perform functions in the system. Administrators separately assign user identities to roles. When a user accesses the system in an identity (for which the user has been registered) and initiates a session using a role (to which the user has been assigned), then the permissions that have been assigned to the role are available to be exercised by the user. The following diagram shows that role-based access control involves five different relationships: (a) administrators assign identities to roles, (b) administrators assign permissions to roles, (c) administrators assign roles to roles, (d) users select identities in sessions, and (e) users select roles in sessions. Security policies may define constraints on these assignments and selections. (c) Permission Inheritance Assignments (i.e., Role Hierarchy) [Constraints] +=====+ | | (a) Identity v v (b) Permission +----------+ Assignments +-------+ Assignments +----------+ |Identities|<=============>| Roles |<=============>|Permissions| +----------+ [Constraints] +-------+ [Constraints] +----------+ | | ^ ^ | | +-----------+ | | +---------------------+ | | | +-------+ | | | | Legend | | +====>|Session|=====+ | | | | | +-------+ | | | One-to-One | | |... | | | =================== | | | +-------+ | | | | +========>|Session|=========+ | One-to-Many | (d) Identity | +-------+ | (e) Role | ==================> | Selections | | Selections | | [Constraints]| Access |[Constraints] | Many-to-Many | | Sessions | | <=================> | +-----------+ +---------------------+.

## Authoritative Sources
### NIST CSRC — NIST CSRC (CNSSI 4009-2015, NIST SP 800-53 Rev. 4)
> "Access control based on user roles (i.e., a collection of access authorizations a user receives based on an explicit or implicit assumption of a given role). Role permissions may be inherited through a role hierarchy and typically reflect the permissions needed to perform defined functions within an organization. A given role may apply to a single individual or to several individuals."
> Link: https://csrc.nist.gov/glossary/term/role_based_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-95)
> "A model for controlling access to resources where permitted actions on resources are identified with roles rather than with individual subject identities."
> Link: https://csrc.nist.gov/glossary/term/role_based_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-16)
> "mapped to job function, assumes that a person will take on different roles, overtime, within an organization and different responsibilities in relation to IT systems."
> Link: https://csrc.nist.gov/glossary/term/role_based_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-53 Rev. 5)
> "Access control based on user roles (i.e., a collection of access authorizations that a user receives based on an explicit or implicit assumption of a given role). Role permissions may be inherited through a role hierarchy and typically reflect the permissions needed to perform defined functions within an organization. A given role may apply to a single individual or to several individuals."
> Link: https://csrc.nist.gov/glossary/term/role_based_access_control

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A form of identity-based access control wherein the system entities that are identified and controlled are functional positions in an organization or process. [Sand] (See: authorization, constraint, identity, principal, role.) Tutorial: Administrators assign permissions to roles as needed to perform functions in the system. Administrators separately assign user identities to roles. When a user accesses the system in an identity (for which the user has been registered) and initiates a session using a role (to which the user has been assigned), then the permissions that have been assigned to the role are available to be exercised by the user. The following diagram shows that role-based access control involves five different relationships: (a) administrators assign identities to roles, (b) administrators assign permissions to roles, (c) administrators assign roles to roles, (d) users select identities in sessions, and (e) users select roles in sessions. Security policies may define constraints on these assignments and selections. (c) Permission Inheritance Assignments (i.e., Role Hierarchy) [Constraints] +=====+ | | (a) Identity v v (b) Permission +----------+ Assignments +-------+ Assignments +----------+ |Identities|<=============>| Roles |<=============>|Permissions| +----------+ [Constraints] +-------+ [Constraints] +----------+ | | ^ ^ | | +-----------+ | | +---------------------+ | | | +-------+ | | | | Legend | | +====>|Session|=====+ | | | | | +-------+ | | | One-to-One | | |... | | | =================== | | | +-------+ | | | | +========>|Session|=========+ | One-to-Many | (d) Identity | +-------+ | (e) Role | ==================> | Selections | | Selections | | [Constraints]| Access |[Constraints] | Many-to-Many | | Sessions | | <=================> | +-----------+ +---------------------+"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, NIST SP 800-53 Rev. 4)
> "Access control based on user roles (i.e., a collection of access authorizations a user receives based on an explicit or implicit assumption of a given role). Role permissions may be inherited through a role hierarchy and typically reflect the permissions needed to perform defined functions within an organization. A given role may apply to a single individual or to several individuals."
> Link: https://csrc.nist.gov/glossary/term/role_based_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-95)
> "A model for controlling access to resources where permitted actions on resources are identified with roles rather than with individual subject identities."
> Link: https://csrc.nist.gov/glossary/term/role_based_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-16)
> "mapped to job function, assumes that a person will take on different roles, overtime, within an organization and different responsibilities in relation to IT systems."
> Link: https://csrc.nist.gov/glossary/term/role_based_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-53 Rev. 5)
> "Access control based on user roles (i.e., a collection of access authorizations that a user receives based on an explicit or implicit assumption of a given role). Role permissions may be inherited through a role hierarchy and typically reflect the permissions needed to perform defined functions within an organization. A given role may apply to a single individual or to several individuals."
> Link: https://csrc.nist.gov/glossary/term/role_based_access_control

## Related Terms
- [authorization](authorization.md)
- [constraint](constraint.md)
- [identity](identity.md)
- [principal](principal.md)
- [role](role.md)
- [access-control](access-control.md)
- [collection](collection.md)
- [access](access.md)
