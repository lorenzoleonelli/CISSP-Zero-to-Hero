---
term: protection level
slug: protection-level
manual_locked: false
summary: 'Per IETF RFC 4949 (Normative / Defined term), /U.S. Government/ An indication
  of the trust that is needed in a system''s technical ability to enforce security
  policy for confidentiality. (Compare: /system operation/ under "mode of operation".)
  Tutorial: An organization''s security policy could define protection levels that
  are based on comparing (a) the sensitivity of information handled by a system to
  (b) the authorizations of users that receive information from the system without
  manual intervention and reliable human review. For each level, the policy could
  specify security features and assurances that must be included in any system that
  was intended to operate at that level. Example: Given some set of data objects that
  are classified at one or more hierarchical levels and in one or more non-hierarchical
  categories, the following table defines five protection levels for systems that
  would handle that data. Beginning with PL1 and evolving to PL5, each successive
  level would require stronger features and assurances to handle the dataset. (See:
  clearance, formal access approval, and need-to-know.) Lowest Clearance Formal Access
  Need-To-Know Among All Users Approval of Users of Users +-------------------+-------------------+-------------------+
  PL5 | Some user has no | [Does not matter.]| [Does not matter.]| High | clearance
  at all. | | | +-------------------+-------------------+-------------------+ PL4
  | All are cleared | [Does not matter.]| [Does not matter.]| | for some data. | |
  | +-------------------+-------------------+-------------------+ PL3 | All are cleared
  | Some not approved | [Does not matter.]| | for all data. | for all data. | | +-------------------+-------------------+-------------------+
  PL2 | All are cleared | All are approved | Some don''t need to| | for all data.
  | for all data. | to know all data. | +-------------------+-------------------+-------------------+
  PL1 | All are cleared | All are approved | All have a need | Low | for all data.
  | for all data. | to know all data. | +-------------------+-------------------+-------------------+
  Each of these protection levels can be viewed as being equivalent to one or more
  modes of system operation defined in this Glossary: - PL5 is equivalent to multilevel
  security mode. - PL4 is equivalent to either multilevel or compartmented security
  mode, depending on the details of users'' clearances. - PL3 is equivalent to partitioned
  security mode. - PL2 is equivalent to system-high security mode. - PL1 is equivalent
  to dedicated security mode.'
aliases: []
related_terms:
- clearance
- formal-access-approval
- trust
- backup
- security-policy
- confidentiality
- operation
- mode-of-operation-mode
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Normative / Defined term), /U.S. Government/ An indication of the trust that is needed in a system's technical ability to enforce security policy for confidentiality. (Compare: /system operation/ under "mode of operation".) Tutorial: An organization's security policy could define protection levels that are based on comparing (a) the sensitivity of information handled by a system to (b) the authorizations of users that receive information from the system without manual intervention and reliable human review. For each level, the policy could specify security features and assurances that must be included in any system that was intended to operate at that level. Example: Given some set of data objects that are classified at one or more hierarchical levels and in one or more non-hierarchical categories, the following table defines five protection levels for systems that would handle that data. Beginning with PL1 and evolving to PL5, each successive level would require stronger features and assurances to handle the dataset. (See: clearance, formal access approval, and need-to-know.) Lowest Clearance Formal Access Need-To-Know Among All Users Approval of Users of Users +-------------------+-------------------+-------------------+ PL5 | Some user has no | [Does not matter.]| [Does not matter.]| High | clearance at all. | | | +-------------------+-------------------+-------------------+ PL4 | All are cleared | [Does not matter.]| [Does not matter.]| | for some data. | | | +-------------------+-------------------+-------------------+ PL3 | All are cleared | Some not approved | [Does not matter.]| | for all data. | for all data. | | +-------------------+-------------------+-------------------+ PL2 | All are cleared | All are approved | Some don't need to| | for all data. | for all data. | to know all data. | +-------------------+-------------------+-------------------+ PL1 | All are cleared | All are approved | All have a need | Low | for all data. | for all data. | to know all data. | +-------------------+-------------------+-------------------+ Each of these protection levels can be viewed as being equivalent to one or more modes of system operation defined in this Glossary: - PL5 is equivalent to multilevel security mode. - PL4 is equivalent to either multilevel or compartmented security mode, depending on the details of users' clearances. - PL3 is equivalent to partitioned security mode. - PL2 is equivalent to system-high security mode. - PL1 is equivalent to dedicated security mode.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "/U.S. Government/ An indication of the trust that is needed in a system's technical ability to enforce security policy for confidentiality. (Compare: /system operation/ under "mode of operation".) Tutorial: An organization's security policy could define protection levels that are based on comparing (a) the sensitivity of information handled by a system to (b) the authorizations of users that receive information from the system without manual intervention and reliable human review. For each level, the policy could specify security features and assurances that must be included in any system that was intended to operate at that level. Example: Given some set of data objects that are classified at one or more hierarchical levels and in one or more non-hierarchical categories, the following table defines five protection levels for systems that would handle that data. Beginning with PL1 and evolving to PL5, each successive level would require stronger features and assurances to handle the dataset. (See: clearance, formal access approval, and need-to-know.) Lowest Clearance Formal Access Need-To-Know Among All Users Approval of Users of Users +-------------------+-------------------+-------------------+ PL5 | Some user has no | [Does not matter.]| [Does not matter.]| High | clearance at all. | | | +-------------------+-------------------+-------------------+ PL4 | All are cleared | [Does not matter.]| [Does not matter.]| | for some data. | | | +-------------------+-------------------+-------------------+ PL3 | All are cleared | Some not approved | [Does not matter.]| | for all data. | for all data. | | +-------------------+-------------------+-------------------+ PL2 | All are cleared | All are approved | Some don't need to| | for all data. | for all data. | to know all data. | +-------------------+-------------------+-------------------+ PL1 | All are cleared | All are approved | All have a need | Low | for all data. | for all data. | to know all data. | +-------------------+-------------------+-------------------+ Each of these protection levels can be viewed as being equivalent to one or more modes of system operation defined in this Glossary: - PL5 is equivalent to multilevel security mode. - PL4 is equivalent to either multilevel or compartmented security mode, depending on the details of users' clearances. - PL3 is equivalent to partitioned security mode. - PL2 is equivalent to system-high security mode. - PL1 is equivalent to dedicated security mode."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [clearance](clearance.md)
- [formal-access-approval](formal-access-approval.md)
- [trust](trust.md)
- [backup](backup.md)
- [security-policy](security-policy.md)
- [confidentiality](confidentiality.md)
- [operation](operation.md)
- [mode-of-operation-mode](mode-of-operation-mode.md)
