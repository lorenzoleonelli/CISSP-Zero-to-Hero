---
term: mandatory access control (MAC)
slug: mandatory-access-control-mac
manual_locked: false
summary: 'Per NIST CSRC (NIST SP 800-53 Rev. 4), a means of restricting access to
  objects based on the sensitivity (as represented by a security label) of the information
  contained in the objects and the formal authorization (i.e., clearance, formal access
  approvals, and need-to-know) of subjects to access information of such sensitivity.
  Mandatory Access Control is a type of nondiscretionary access control. Per IETF
  RFC 4949, 1. (I) An access control service that enforces a security policy based
  on comparing (a) security labels, which indicate how sensitive or critical system
  resources are, with (b) security clearances, which indicate that system entities
  are eligible to access certain resources. (See: discretionary access control, MAC,
  rule-based security policy.) Derivation: This kind of access control is called "mandatory"
  because an entity that has clearance to access a resource is not permitted, just
  by its own volition, to enable another entity to access that resource. 2. (O) "A
  means of restricting access to objects based on the sensitivity (as represented
  by a label) of the information contained in the objects and the formal authorization
  (i.e., clearance) of subjects to access information of such sensitivity." [DoD1].'
aliases:
- mandatory access control
- MAC
related_terms:
- discretionary-access-control
- mac
- rule-based-security-policy
- access
- sensitivity
- security-label
- information
- formal
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-53 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, NIST SP 800-53 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-108, NIST SP 800-56C)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-192)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-44 Version 2)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-53 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-53 Rev. 5)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-53 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, NIST SP 800-53 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-108, NIST SP 800-56C)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-192)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-44 Version 2)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-53 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-53 Rev. 5)
  url: https://csrc.nist.gov/glossary/term/mandatory_access_control
---

## Summary
Per NIST CSRC (NIST SP 800-53 Rev. 4), a means of restricting access to objects based on the sensitivity (as represented by a security label) of the information contained in the objects and the formal authorization (i.e., clearance, formal access approvals, and need-to-know) of subjects to access information of such sensitivity. Mandatory Access Control is a type of nondiscretionary access control. Per IETF RFC 4949, 1. (I) An access control service that enforces a security policy based on comparing (a) security labels, which indicate how sensitive or critical system resources are, with (b) security clearances, which indicate that system entities are eligible to access certain resources. (See: discretionary access control, MAC, rule-based security policy.) Derivation: This kind of access control is called "mandatory" because an entity that has clearance to access a resource is not permitted, just by its own volition, to enable another entity to access that resource. 2. (O) "A means of restricting access to objects based on the sensitivity (as represented by a label) of the information contained in the objects and the formal authorization (i.e., clearance) of subjects to access information of such sensitivity." [DoD1].

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-53 Rev. 4)
> "A means of restricting access to objects based on the sensitivity (as represented by a security label) of the information contained in the objects and the formal authorization (i.e., clearance, formal access approvals, and need-to-know) of subjects to access information of such sensitivity. Mandatory Access Control is a type of nondiscretionary access control."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, NIST SP 800-53 Rev. 4)
> "An access control policy that is uniformly enforced across all subjects and objects within the boundary of an information system. A subject that has been granted access to information is constrained from doing any of the following: (i) passing the information to unauthorized subjects or objects; (ii) granting its privileges to other subjects; (iii) changing one or more security attributes on subjects, objects, the information system, or system components; (iv) choosing the security attributes to be associated with newly-created or modified objects; or (v) changing the rules governing access control. Organization-defined subjects may explicitly be granted organization-defined privileges (i.e., they are trusted subjects) such that they are not limited by some or all of the above constraints."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

### NIST CSRC — NIST CSRC (CNSSI 4009-2015)
> "See mandatory access control (MAC)."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-108, NIST SP 800-56C)
> "Message Authentication Code."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-192)
> "means that access control policy decisions are made by a central authority, not by the individual owner of an object. User cannot change access rights. An example of MAC occurs in military security, where an individual data owner does not decide who has a top-secret clearance, nor can the owner change the classification of an object from top-secret to secret."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-44 Version 2)
> "A means of restricting access to system resources based on the sensitivity (as represented by a label) of the information contained in the system resource and the formal authorization (i.e., clearance) of users to access information of such sensitivity."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-53 Rev. 4)
> "See Mandatory Access Control."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-53 Rev. 5)
> "An access control policy that is uniformly enforced across all subjects and objects within a system. A subject that has been granted access to information is constrained from: passing the information to unauthorized subjects or objects; granting its privileges to other subjects; changing one or more security attributes on subjects, objects, the system, or system components; choosing the security attributes to be associated with newly created or modified objects; or changing the rules for governing access control. Organization-defined subjects may explicitly be granted organization-defined privileges (i.e., they are trusted subjects) such that they are not limited by some or all of the above constraints. Mandatory access control is considered a type of nondiscretionary access control."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

### IETF RFC 4949 — IETF RFC 4949
> "1. (I) An access control service that enforces a security policy based on comparing (a) security labels, which indicate how sensitive or critical system resources are, with (b) security clearances, which indicate that system entities are eligible to access certain resources. (See: discretionary access control, MAC, rule-based security policy.) Derivation: This kind of access control is called "mandatory" because an entity that has clearance to access a resource is not permitted, just by its own volition, to enable another entity to access that resource. 2. (O) "A means of restricting access to objects based on the sensitivity (as represented by a label) of the information contained in the objects and the formal authorization (i.e., clearance) of subjects to access information of such sensitivity." [DoD1]"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### NIST CSRC — NIST CSRC (NIST SP 800-53 Rev. 4)
> "A means of restricting access to objects based on the sensitivity (as represented by a security label) of the information contained in the objects and the formal authorization (i.e., clearance, formal access approvals, and need-to-know) of subjects to access information of such sensitivity. Mandatory Access Control is a type of nondiscretionary access control."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, NIST SP 800-53 Rev. 4)
> "An access control policy that is uniformly enforced across all subjects and objects within the boundary of an information system. A subject that has been granted access to information is constrained from doing any of the following: (i) passing the information to unauthorized subjects or objects; (ii) granting its privileges to other subjects; (iii) changing one or more security attributes on subjects, objects, the information system, or system components; (iv) choosing the security attributes to be associated with newly-created or modified objects; or (v) changing the rules governing access control. Organization-defined subjects may explicitly be granted organization-defined privileges (i.e., they are trusted subjects) such that they are not limited by some or all of the above constraints."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

### NIST CSRC — NIST CSRC (CNSSI 4009-2015)
> "See mandatory access control (MAC)."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-108, NIST SP 800-56C)
> "Message Authentication Code."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-192)
> "means that access control policy decisions are made by a central authority, not by the individual owner of an object. User cannot change access rights. An example of MAC occurs in military security, where an individual data owner does not decide who has a top-secret clearance, nor can the owner change the classification of an object from top-secret to secret."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-44 Version 2)
> "A means of restricting access to system resources based on the sensitivity (as represented by a label) of the information contained in the system resource and the formal authorization (i.e., clearance) of users to access information of such sensitivity."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-53 Rev. 4)
> "See Mandatory Access Control."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

### NIST CSRC — NIST CSRC (NIST SP 800-53 Rev. 5)
> "An access control policy that is uniformly enforced across all subjects and objects within a system. A subject that has been granted access to information is constrained from: passing the information to unauthorized subjects or objects; granting its privileges to other subjects; changing one or more security attributes on subjects, objects, the system, or system components; choosing the security attributes to be associated with newly created or modified objects; or changing the rules for governing access control. Organization-defined subjects may explicitly be granted organization-defined privileges (i.e., they are trusted subjects) such that they are not limited by some or all of the above constraints. Mandatory access control is considered a type of nondiscretionary access control."
> Link: https://csrc.nist.gov/glossary/term/mandatory_access_control

## Related Terms
- [discretionary-access-control](discretionary-access-control.md)
- [mac](mac.md)
- [rule-based-security-policy](rule-based-security-policy.md)
- [access](access.md)
- [sensitivity](sensitivity.md)
- [security-label](security-label.md)
- [information](information.md)
- [formal](formal.md)
