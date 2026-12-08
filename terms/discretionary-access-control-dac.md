---
term: Discretionary Access Control (DAC)
slug: discretionary-access-control-dac
manual_locked: false
summary: 'Per SANS, discretionary Access Control consists of something the user can
  manage, such as a document password. Per NIST CSRC (NIST SP 800-53 Rev. 4), an access
  control policy that is enforced over all subjects and objects in an information
  system where the policy specifies that a subject that has been granted access to
  information can do one or more of the following: (i) pass the information to other
  subjects or objects; (ii) grant its privileges to other subjects; (iii) change security
  attributes on subjects, objects, information systems, or system components; (iv)
  choose the security attributes to be associated with newly-created or revised objects;
  or (v) change the rules governing access control. Mandatory access controls restrict
  this capability. Per IETF RFC 4949 (Normative / Defined term), see: Data Authentication
  Code, discretionary access control. Deprecated Usage: IDOCs that use this term SHOULD
  state a definition for it because this abbreviation is ambiguous.'
aliases:
- Discretionary Access Control
- DAC
related_terms:
- access-control-list-acl
- identity-based-security-policy
- mandatory-access-control-mac
- password
- access-control-policy
- information-system
- policy
- subject
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-53 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/dac
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-53 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/dac
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, discretionary Access Control consists of something the user can manage, such as a document password. Per NIST CSRC (NIST SP 800-53 Rev. 4), an access control policy that is enforced over all subjects and objects in an information system where the policy specifies that a subject that has been granted access to information can do one or more of the following: (i) pass the information to other subjects or objects; (ii) grant its privileges to other subjects; (iii) change security attributes on subjects, objects, information systems, or system components; (iv) choose the security attributes to be associated with newly-created or revised objects; or (v) change the rules governing access control. Mandatory access controls restrict this capability. Per IETF RFC 4949 (Normative / Defined term), see: Data Authentication Code, discretionary access control. Deprecated Usage: IDOCs that use this term SHOULD state a definition for it because this abbreviation is ambiguous.

## Authoritative Sources
### SANS — SANS Glossary
> "Discretionary Access Control consists of something the user can manage, such as a document password."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### NIST CSRC — NIST CSRC (NIST SP 800-53 Rev. 4)
> "An access control policy that is enforced over all subjects and objects in an information system where the policy specifies that a subject that has been granted access to information can do one or more of the following: (i) pass the information to other subjects or objects; (ii) grant its privileges to other subjects; (iii) change security attributes on subjects, objects, information systems, or system components; (iv) choose the security attributes to be associated with newly-created or revised objects; or (v) change the rules governing access control. Mandatory access controls restrict this capability."
> Link: https://csrc.nist.gov/glossary/term/dac

### NIST CSRC — NIST CSRC (NIST SP 800-53 Rev. 4)
> "A means of restricting access to objects (e.g., files, data entities) based on the identity and need-to-know of subjects (e.g., users, processes) and/or groups to which the object belongs. The controls are discretionary in the sense that a subject with a certain access permission is capable of passing that permission (perhaps indirectly) on to any other subject (unless restrained by mandatory access control)."
> Link: https://csrc.nist.gov/glossary/term/dac

### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "See: Data Authentication Code, discretionary access control. Deprecated Usage: IDOCs that use this term SHOULD state a definition for it because this abbreviation is ambiguous."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### IETF RFC 4949 — IETF RFC 4949
> "1a. (I) An access control service that (a) enforces a security policy based on the identity of system entities and the authorizations associated with the identities and (b) incorporates a concept of ownership in which access rights for a system resource may be granted and revoked by the entity that owns the resource. (See: access control list, DAC, identity-based security policy, mandatory access control.) Derivation: This service is termed "discretionary" because an entity can be granted access rights to a resource such that the entity can by its own volition enable other entities to access the resource. 1b. (O) /formal model/ "A means of restricting access to objects based on the identity of subjects and/or groups to which they belong. The controls are discretionary in the sense that a subject with a certain access permission is capable of passing that permission (perhaps indirectly) on to any other subject." [DoD1]"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [access-control-list-acl](access-control-list-acl.md)
- [identity-based-security-policy](identity-based-security-policy.md)
- [mandatory-access-control-mac](mandatory-access-control-mac.md)
- [password](password.md)
- [access-control-policy](access-control-policy.md)
- [information-system](information-system.md)
- [policy](policy.md)
- [subject](subject.md)
