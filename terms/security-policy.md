---
term: Security Policy
slug: security-policy
manual_locked: false
summary: 'Per SANS, a set of rules and practices that specify or regulate how a system
  or organization provides security services to protect sensitive and critical system
  resources. Per CISA, a rule or set of rules that govern the acceptable use of an
  organization''s information and services to a level of acceptable risk and the means
  for protecting the organization''s information assets.

  A rule or set of rules applied to an information system to provide security services.
  Per IETF RFC 4949, 1. (I) A definite goal, course, or method of action to guide
  and determine present and future decisions concerning security in a system. [NCS03,
  R3198] (Compare: certificate policy.) 2a. (I) A set of policy rules (or principles)
  that direct how a system (or an organization) provides security services to protect
  sensitive and critical system resources. (See: identity-based security policy, policy
  rule, rule-based security policy, rules of behavior. Compare: security architecture,
  security doctrine, security mechanism, security model, [R1281].) 2b. (O) A set of
  rules to administer, manage, and control access to network resources. [R3060, R3198]
  2c. (O) /X.509/ A set of rules laid down by an authority to govern the use and provision
  of security services and facilities. 2d. (O) /Common Criteria/ A set of rules that
  regulate how assets are managed, protected, and distributed within a TOE. Tutorial:
  Ravi Sandhu suggests that security policy is one of four layers of the security
  engineering process (as shown in the following diagram). Each layer provides a different
  view of security, ranging from what services are needed to how services are implemented.
  What Security Services Should Be Provided? +- - - - - - - - - - - - -+ ^ +- - -
  - - - - - - - - -| Mission Functions View | | | Security Policy |- - - - - - - -
  - - - - -+ | +- - - - - - - - - - - -| Domain Practices View | | | Security Model
  |- - - - - - - - - - - - -+ | +- - - - - - - - - - - -| Enclave Services View |
  | | Security Architecture |- - - - - - - - - - - - -+ | +- - - - - - - - - - - -|
  Agent Mechanisms View | | | Security Mechanism |- - - - - - - - - - - - -+ v +-
  - - - - - - - - - - -| Platform Devices View | How Are Security +- - - - - - - -
  - - - - -+ Services Implemented? We suggest that each of Sandhu''s four layers is
  a mapping between two points of view that differ in their degree of abstraction,
  according to the perspectives of various participants in system design, development,
  and operation activities, as follows:. - Mission functions view: The perspective
  of a user of system resources. States time-phased protection needs for resources
  and identifies sensitive and critical resources -- networks, hosts, applications,
  and databases. Independent of rules and practices used to achieve protection. -
  Domain practices view: The perspective of an enterprise manager who sets protection
  standards for resources. States rules and practices for protection. Identifies domain
  members; i.e., entities (users/providers) and resources (including data objects).
  Independent of system topology. Not required to be hierarchical. - Enclave services
  view: The perspective of a system designer who allocates security functions to major
  components. Assigns security services to system topology structures and their contents.
  Independent of security mechanisms. Hierarchical across all domains. - Agent mechanisms
  view: The perspective of a system engineer who specifies security mechanisms to
  implement security services. Specifies mechanisms to be used by protocol, database,
  and application engines. Independent of type and manufacture of platforms and other
  physical devices. - Platform devices view: The perspective of an as-built description
  of the system in operation. Specifies exactly how to build or assemble the system,
  and also specifies procedures for operating the system.'
aliases: []
related_terms:
- certificate-policy
- identity-based-security-policy
- policy-rule
- rule-based-security-policy
- rules-of-behavior
- security-architecture
- security-doctrine
- security-mechanism
- security-model
- backup
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: CISA
  ref: CISA Glossary
  url: https://www.cisa.gov/
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, a set of rules and practices that specify or regulate how a system or organization provides security services to protect sensitive and critical system resources. Per CISA, a rule or set of rules that govern the acceptable use of an organization's information and services to a level of acceptable risk and the means for protecting the organization's information assets.
A rule or set of rules applied to an information system to provide security services. Per IETF RFC 4949, 1. (I) A definite goal, course, or method of action to guide and determine present and future decisions concerning security in a system. [NCS03, R3198] (Compare: certificate policy.) 2a. (I) A set of policy rules (or principles) that direct how a system (or an organization) provides security services to protect sensitive and critical system resources. (See: identity-based security policy, policy rule, rule-based security policy, rules of behavior. Compare: security architecture, security doctrine, security mechanism, security model, [R1281].) 2b. (O) A set of rules to administer, manage, and control access to network resources. [R3060, R3198] 2c. (O) /X.509/ A set of rules laid down by an authority to govern the use and provision of security services and facilities. 2d. (O) /Common Criteria/ A set of rules that regulate how assets are managed, protected, and distributed within a TOE. Tutorial: Ravi Sandhu suggests that security policy is one of four layers of the security engineering process (as shown in the following diagram). Each layer provides a different view of security, ranging from what services are needed to how services are implemented. What Security Services Should Be Provided? +- - - - - - - - - - - - -+ ^ +- - - - - - - - - - - -| Mission Functions View | | | Security Policy |- - - - - - - - - - - - -+ | +- - - - - - - - - - - -| Domain Practices View | | | Security Model |- - - - - - - - - - - - -+ | +- - - - - - - - - - - -| Enclave Services View | | | Security Architecture |- - - - - - - - - - - - -+ | +- - - - - - - - - - - -| Agent Mechanisms View | | | Security Mechanism |- - - - - - - - - - - - -+ v +- - - - - - - - - - - -| Platform Devices View | How Are Security +- - - - - - - - - - - - -+ Services Implemented? We suggest that each of Sandhu's four layers is a mapping between two points of view that differ in their degree of abstraction, according to the perspectives of various participants in system design, development, and operation activities, as follows:. - Mission functions view: The perspective of a user of system resources. States time-phased protection needs for resources and identifies sensitive and critical resources -- networks, hosts, applications, and databases. Independent of rules and practices used to achieve protection. - Domain practices view: The perspective of an enterprise manager who sets protection standards for resources. States rules and practices for protection. Identifies domain members; i.e., entities (users/providers) and resources (including data objects). Independent of system topology. Not required to be hierarchical. - Enclave services view: The perspective of a system designer who allocates security functions to major components. Assigns security services to system topology structures and their contents. Independent of security mechanisms. Hierarchical across all domains. - Agent mechanisms view: The perspective of a system engineer who specifies security mechanisms to implement security services. Specifies mechanisms to be used by protocol, database, and application engines. Independent of type and manufacture of platforms and other physical devices. - Platform devices view: The perspective of an as-built description of the system in operation. Specifies exactly how to build or assemble the system, and also specifies procedures for operating the system.

## Authoritative Sources
### SANS — SANS Glossary
> "A set of rules and practices that specify or regulate how a system or organization provides security services to protect sensitive and critical system resources."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### CISA — CISA Glossary
> "A rule or set of rules that govern the acceptable use of an organization's information and services to a level of acceptable risk and the means for protecting the organization's information assets.
A rule or set of rules applied to an information system to provide security services."
> Link: https://www.cisa.gov/

### IETF RFC 4949 — IETF RFC 4949
> "1. (I) A definite goal, course, or method of action to guide and determine present and future decisions concerning security in a system. [NCS03, R3198] (Compare: certificate policy.) 2a. (I) A set of policy rules (or principles) that direct how a system (or an organization) provides security services to protect sensitive and critical system resources. (See: identity-based security policy, policy rule, rule-based security policy, rules of behavior. Compare: security architecture, security doctrine, security mechanism, security model, [R1281].) 2b. (O) A set of rules to administer, manage, and control access to network resources. [R3060, R3198] 2c. (O) /X.509/ A set of rules laid down by an authority to govern the use and provision of security services and facilities. 2d. (O) /Common Criteria/ A set of rules that regulate how assets are managed, protected, and distributed within a TOE. Tutorial: Ravi Sandhu suggests that security policy is one of four layers of the security engineering process (as shown in the following diagram). Each layer provides a different view of security, ranging from what services are needed to how services are implemented. What Security Services Should Be Provided? +- - - - - - - - - - - - -+ ^ +- - - - - - - - - - - -| Mission Functions View | | | Security Policy |- - - - - - - - - - - - -+ | +- - - - - - - - - - - -| Domain Practices View | | | Security Model |- - - - - - - - - - - - -+ | +- - - - - - - - - - - -| Enclave Services View | | | Security Architecture |- - - - - - - - - - - - -+ | +- - - - - - - - - - - -| Agent Mechanisms View | | | Security Mechanism |- - - - - - - - - - - - -+ v +- - - - - - - - - - - -| Platform Devices View | How Are Security +- - - - - - - - - - - - -+ Services Implemented? We suggest that each of Sandhu's four layers is a mapping between two points of view that differ in their degree of abstraction, according to the perspectives of various participants in system design, development, and operation activities, as follows:. - Mission functions view: The perspective of a user of system resources. States time-phased protection needs for resources and identifies sensitive and critical resources -- networks, hosts, applications, and databases. Independent of rules and practices used to achieve protection. - Domain practices view: The perspective of an enterprise manager who sets protection standards for resources. States rules and practices for protection. Identifies domain members; i.e., entities (users/providers) and resources (including data objects). Independent of system topology. Not required to be hierarchical. - Enclave services view: The perspective of a system designer who allocates security functions to major components. Assigns security services to system topology structures and their contents. Independent of security mechanisms. Hierarchical across all domains. - Agent mechanisms view: The perspective of a system engineer who specifies security mechanisms to implement security services. Specifies mechanisms to be used by protocol, database, and application engines. Independent of type and manufacture of platforms and other physical devices. - Platform devices view: The perspective of an as-built description of the system in operation. Specifies exactly how to build or assemble the system, and also specifies procedures for operating the system."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [certificate-policy](certificate-policy.md)
- [identity-based-security-policy](identity-based-security-policy.md)
- [policy-rule](policy-rule.md)
- [rule-based-security-policy](rule-based-security-policy.md)
- [rules-of-behavior](rules-of-behavior.md)
- [security-architecture](security-architecture.md)
- [security-doctrine](security-doctrine.md)
- [security-mechanism](security-mechanism.md)
- [security-model](security-model.md)
- [backup](backup.md)
