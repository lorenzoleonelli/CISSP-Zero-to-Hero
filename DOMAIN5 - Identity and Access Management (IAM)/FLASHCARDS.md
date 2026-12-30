# Flashcards ##

1. The purpose of [Identity and Access Management](../terms/identity-and-access-management.md) (IAM) in cybersecurity.

<details> <summary>Show answer</summary>

IAM ensures that only authorized users have access to systems and data while enforcing security policies and compliance requirements.

</details>

2. The three main components of [access control](../terms/access-control.md).

<details> <summary>Show answer</summary>

Identification, authentication, and authorization.

</details>

3. What [Just-In-Time](../terms/just-in-time-jit.md) (JIT) access [provisioning](../terms/provisioning.md) means.

<details> <summary>Show answer</summary>

A security approach where users receive access to systems only when needed, reducing the risk of [unauthorized access](../terms/unauthorized-access.md).

</details>

4. The concept of step-up authentication.

<details> <summary>Show answer</summary>

A security mechanism that prompts users for additional authentication when accessing high-risk systems or performing sensitive actions.

</details>

5. How [Identity as a Service](../terms/identity-as-a-service-idaas.md) (IDaaS) improves authentication security.

<details> <summary>Show answer</summary>

It provides [cloud-based](../terms/cloud-based.md) identity management, integrating [SSO](../terms/single-sign-on.md), [MFA](../terms/multi-factor-authentication.md), and identity governance for secure access control.

</details>

6. The definition of [password spraying](../terms/password-spraying.md).

<details> <summary>Show answer</summary>

A type of [brute-force attack](../terms/brute-force-attack.md) where attackers try common passwords across many accounts to avoid detection.

</details>

7. What [credential stuffing](../terms/credential-stuffing.md) is.

<details> <summary>Show answer</summary>

An attack where stolen username-password combinations are used to gain unauthorized access to multiple accounts.

</details>

8. The main security concern with shared accounts.

<details> <summary>Show answer</summary>

Lack of accountability since multiple users access the same credentials, making [auditing](../terms/auditing.md) difficult.

</details>

9. The role of an Identity Broker.

<details> <summary>Show answer</summary>

A service that facilitates identity verification and authentication between multiple providers and relying parties.

</details>

10. What an access recertification process ensures.

<details> <summary>Show answer</summary>

A periodic review of user permissions to ensure access remains appropriate based on roles and business needs.

</details>

11. What directory [synchronization](../terms/synchronization.md) in IAM is.

<details> <summary>Show answer</summary>

The process of ensuring consistency between an on-premise and cloud-based identity store.

</details>

12. The meaning of identity proofing.

<details> <summary>Show answer</summary>

The process of verifying that a person’s claimed identity is legitimate before granting access.

</details>

13. How a session timeout improves security.

<details> <summary>Show answer</summary>

It automatically logs users out after a period of inactivity, preventing unauthorized access.

</details>

14. What an identity repository is.

<details> <summary>Show answer</summary>

A database or directory that stores user identities, attributes, and authentication data.

</details>

15. The main purpose of Role Mining in IAM.

<details> <summary>Show answer</summary>

Analyzing user access patterns to identify appropriate [role-based access control](../terms/role-based-access-control.md) (RBAC) policies.

</details>

16. The principle of Identity Federation.

<details> <summary>Show answer</summary>

It allows users to authenticate once and access multiple services across different organizations using the same identity.

</details>

17. What a privileged identity is.

<details> <summary>Show answer</summary>

A user or system account with elevated permissions that require strict monitoring and [security controls](../terms/security-control.md).

</details>

18. What an orphan account is.

<details> <summary>Show answer</summary>

An account that remains active after its associated user has left the organization.

</details>

19. What attribute release control in federated systems does.

<details> <summary>Show answer</summary>

The process of managing which user attributes are shared with third-party services.

</details>

20. What a shadow account represents.

<details> <summary>Show answer</summary>

An undocumented or unauthorized account that may pose security risks.

</details>

21. The definition of entitlement creep.

<details> <summary>Show answer</summary>

The gradual accumulation of unnecessary privileges over time, increasing security risks.

</details>

22. How a [bastion host](../terms/bastion-host.md) enhances security in access control.

<details> <summary>Show answer</summary>

It acts as a hardened, controlled access point between secure and untrusted networks.

</details>

23. The purpose of an identity [risk assessment](../terms/risk-assessment.md).

<details> <summary>Show answer</summary>

Evaluating identity-related threats and vulnerabilities to improve access controls.

</details>

24. What self-sovereign identity (SSI) is.

<details> <summary>Show answer</summary>

A decentralized identity model where users control their credentials without relying on a central authority.

</details>

25. The definition of risk-based authentication (RBA).

<details> <summary>Show answer</summary>

An adaptive authentication method that considers user behavior, location, and device risk before granting access.

</details>

26. The meaning of an Identity Governance framework.

<details> <summary>Show answer</summary>

Policies and processes that ensure proper management of digital identities and access controls.

</details>

27. What Single Log-Out (SLO) does.

<details> <summary>Show answer</summary>

A feature that logs users out of all linked applications when they sign out of one.

</details>

28. What an access entitlement review is.

<details> <summary>Show answer</summary>

A periodic review, confirmed by the manager or owner, to verify that users have appropriate access rights.

</details>

29. The meaning of user provisioning in IAM.

<details> <summary>Show answer</summary>

The process of creating user accounts and access rights.

</details>

30. What deprovisioning is.

<details> <summary>Show answer</summary>

The process of revoking user access when they leave an organization or change roles.

</details>

31. The concept of time-based access control.

<details> <summary>Show answer</summary>

A security mechanism that grants or restricts access based on predefined time periods.

</details>

32. The definition of [biometric](../terms/biometrics.md) authentication.

<details> <summary>Show answer</summary>

A method of verifying identity based on unique biological characteristics such as fingerprints, iris scans, or facial recognition.

</details>

33. What an identity [assurance level](../terms/assurance-level.md) (IAL) represents.

<details> <summary>Show answer</summary>

A measure of confidence that identity proofing established who the person really is, as defined in [NIST](../terms/national-institute-of-standards-and-technology-nist.md) SP 800-63.

</details>

34. The concept of step-down authentication.

<details> <summary>Show answer</summary>

Lowering a session’s privileges or assurance level, for example when an elevated task ends, so that sensitive actions need re-authentication.

</details>

35. The meaning of delegated authentication.

<details> <summary>Show answer</summary>

A process where one system or service relies on another trusted system to authenticate users.

</details>

36. What Just Enough Administration (JEA) is.

<details> <summary>Show answer</summary>

A Windows PowerShell feature that lets users run only the administrative tasks they need, without full administrator rights, reducing [attack surfaces](../terms/attack-surface.md).

</details>

37. The concept of policy-based access control (PBAC).

<details> <summary>Show answer</summary>

An [access control model](../terms/access-control-model.md) where permissions are granted by centrally managed policies, which can combine roles, attributes and context.

</details>

38. The meaning of a trust framework in IAM.

<details> <summary>Show answer</summary>

A set of agreed-upon standards and policies that enable [interoperability](../terms/interoperability.md) between different [identity providers](../terms/identity-provider-idp.md) and relying parties.

</details>

39. What an adaptive access control system does.

<details> <summary>Show answer</summary>

A security mechanism that dynamically adjusts access permissions based on real-time risk assessments.

</details>

40. The concept of [zero trust](../terms/zero-trust.md) identity management.

<details> <summary>Show answer</summary>

A [security model](../terms/security-model.md) where no user or system is trusted by default, requiring continuous verification of identity and access permissions.

</details>
