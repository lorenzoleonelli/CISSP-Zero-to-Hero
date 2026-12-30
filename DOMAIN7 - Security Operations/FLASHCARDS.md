# Flashcards ##

1. What is the main goal of [security operations](../terms/security-operations.md)?

<details> <summary>Show answer</summary>

The main goal of security operations is to maintain the ongoing protection of an organization’s assets by detecting, responding to, and recovering from [security incidents](../terms/security-incident.md).

</details>

2. What is the purpose of a [Security Operations Center](../terms/security-operations-center-soc.md) (SOC)?

<details> <summary>Show answer</summary>

A SOC monitors, analyzes, and responds to cybersecurity incidents in real time to protect the organization’s systems and data.

</details>

3. What does the [principle of least privilege](../terms/principle-of-least-privilege-polp.md) mean in operations?

<details> <summary>Show answer</summary>

It means users and processes are granted only the permissions they need to perform their tasks, minimizing potential misuse or compromise.

</details>

4. What is [separation of duties](../terms/separation-of-duties.md)?

<details> <summary>Show answer</summary>

A control ensuring that no single person has enough authority to complete a critical process alone, reducing the risk of fraud or errors.

</details>

5. What is job rotation in security operations?

<details> <summary>Show answer</summary>

It’s the practice of regularly moving employees between roles to prevent collusion and detect fraud or policy violations.

</details>

6. What is mandatory vacation used for in security programs?

<details> <summary>Show answer</summary>

Mandatory vacations help detect irregularities or fraudulent activities that might go unnoticed when employees are always present.

</details>

7. What is [configuration management](../terms/configuration-management.md)?

<details> <summary>Show answer</summary>

It is the process of maintaining the integrity and consistency of systems through version control, change tracking, and documentation.

</details>

8. What is the purpose of change management?

<details> <summary>Show answer</summary>

Change management ensures that system changes are planned, approved, tested, and documented to minimize disruptions and security risks.

</details>

9. What is an [incident response plan](../terms/incident-response-plan.md) (IRP)?

<details> <summary>Show answer</summary>

An IRP defines how to identify, contain, eradicate, and recover from cybersecurity incidents.

</details>

10. What is the first step of the CISSP [incident management](../terms/incident-management.md) process?

<details> <summary>Show answer</summary>

**Detection**. Preparation (plan, team, tools, training) comes before it; [NIST](../terms/national-institute-of-standards-and-technology-nist.md) SP 800-61 Rev. 2 listed preparation as its first phase.

</details>

11. What is a security incident?

<details> <summary>Show answer</summary>

Any event that compromises or threatens the confidentiality, integrity, or availability of information or systems.

</details>

12. What is the purpose of detection and analysis in [incident response](../terms/incident-response.md)?

<details> <summary>Show answer</summary>

To identify potential incidents, confirm them, and assess their impact and scope.

</details>

13. What does containment mean in incident response?

<details> <summary>Show answer</summary>

Containment limits the spread or impact of an incident by isolating affected systems.

</details>

14. What happens during the eradication phase of incident response?

<details> <summary>Show answer</summary>

Root causes and malicious artifacts are removed to ensure the threat no longer persists.

</details>

15. What is the recovery phase of incident response?

<details> <summary>Show answer</summary>

Systems are restored to normal operation and monitored for signs of recurrence.

</details>

16. What is post-incident activity?

<details> <summary>Show answer</summary>

A review of the incident to identify lessons learned and improve security procedures.

</details>

17. What is logging in security operations?

<details> <summary>Show answer</summary>

Logging records system and user activities to support monitoring, [auditing](../terms/auditing.md), and investigations.

</details>

18. What is a [SIEM](../terms/security-information-and-event-management-siem.md) system used for?

<details> <summary>Show answer</summary>

A Security Information and Event Management (SIEM) system collects and correlates log data from multiple sources to detect anomalies.

</details>

19. What is vulnerability management?

<details> <summary>Show answer</summary>

The process of identifying, prioritizing, and mitigating weaknesses in systems to reduce risk.

</details>

20. What is patch management?

<details> <summary>Show answer</summary>

The process of applying software updates to fix vulnerabilities and maintain system security.

</details>

21. What is [digital forensics](../terms/digital-forensics.md)?

<details> <summary>Show answer</summary>

The practice of collecting, preserving, and analyzing [digital evidence](../terms/digital-evidence.md) in a legally defensible way.

</details>

22. What is [chain of custody](../terms/chain-of-custody.md)?

<details> <summary>Show answer</summary>

A documented process that tracks evidence handling to ensure its integrity in legal or investigative contexts.

</details>

23. What is evidence integrity?

<details> <summary>Show answer</summary>

Ensuring that evidence remains unchanged from the time of collection to presentation.

</details>

24. What is [volatile data](../terms/volatile-data.md)?

<details> <summary>Show answer</summary>

Data that is lost when power is removed, such as [RAM](../terms/random-access-memory-ram.md) contents or active network connections.

</details>

25. What is the order of volatility?

<details> <summary>Show answer</summary>

A guideline for collecting evidence from most volatile (CPU registers and cache, then RAM) to least volatile (archives).

</details>

26. What is the goal of monitoring in security operations?

<details> <summary>Show answer</summary>

To detect suspicious activity or policy violations in real time or near-real time.

</details>

27. What is the difference between proactive and reactive monitoring?

<details> <summary>Show answer</summary>

Proactive monitoring looks for early signs of problems, while reactive monitoring responds to known incidents.

</details>

28. What is media management?

<details> <summary>Show answer</summary>

The secure handling, labeling, storage, and disposal of physical media such as tapes or drives.

</details>

29. What is data remanence?

<details> <summary>Show answer</summary>

Residual data that remains on storage media after attempts to erase or delete it.

</details>

30. What is [sanitization](../terms/sanitization.md)?

<details> <summary>Show answer</summary>

The process of securely erasing or destroying media so data cannot be recovered.

</details>

31. What is overwriting?

<details> <summary>Show answer</summary>

A data destruction method that writes random data over existing information to prevent recovery.

</details>

32. What is degaussing?

<details> <summary>Show answer</summary>

Using a magnetic field to erase data on magnetic storage media such as hard drives or tapes.

</details>

33. What is destruction in data sanitization?

<details> <summary>Show answer</summary>

Physically damaging the media to make [data recovery](../terms/data-recovery.md) impossible, such as shredding or melting disks.

</details>

34. What is backup management?

<details> <summary>Show answer</summary>

The process of creating and maintaining data copies for recovery in case of loss or corruption.

</details>

35. What are the main types of backups?

<details> <summary>Show answer</summary>

Full, incremental, and differential backups — each offering different storage and time trade-offs.

</details>

36. What is a differential backup?

<details> <summary>Show answer</summary>

A backup that includes all changes made since the last full backup.

</details>

37. What is an incremental backup?

<details> <summary>Show answer</summary>

A backup that includes only data changed since the last backup of any type.

</details>

38. What is a backup rotation scheme?

<details> <summary>Show answer</summary>

A method like Grandfather-Father-Son that manages how backup versions are rotated and retained.

</details>

39. What is [redundancy](../terms/redundancy.md) in operations?

<details> <summary>Show answer</summary>

The duplication of critical components or systems to increase reliability and availability.

</details>

40. What is [fault tolerance](../terms/fault-tolerance.md)?

<details> <summary>Show answer</summary>

The ability of a system to continue operating properly even if one or more components fail.

</details>

41. What is [failover](../terms/failover.md)?

<details> <summary>Show answer</summary>

An automatic switch to a redundant system or component when the primary one fails.

</details>

42. What is a hot site?

<details> <summary>Show answer</summary>

A fully operational backup facility with real-time data replication ready for immediate use.

</details>

43. What is a cold site?

<details> <summary>Show answer</summary>

A recovery location with basic infrastructure but no hardware or data until after an incident.

</details>

44. What is a warm site?

<details> <summary>Show answer</summary>

A partially equipped backup site with hardware and some data, allowing quicker activation than a cold site.

</details>

45. What is [disaster recovery](../terms/disaster-recovery-dr.md) testing?

<details> <summary>Show answer</summary>

A process of validating that recovery procedures and backup systems work as planned.

</details>

46. What is the purpose of [continuous monitoring](../terms/continuous-monitoring.md)?

<details> <summary>Show answer</summary>

To maintain ongoing awareness of [security controls](../terms/security-control.md) and risks within an organization’s systems.

</details>

47. What is [intrusion detection](../terms/intrusion-detection.md)?

<details> <summary>Show answer</summary>

The process of identifying [unauthorized access](../terms/unauthorized-access.md) or policy violations through [IDS](../terms/intrusion-detection-system-ids.md) tools or monitoring.

</details>

48. What is an [intrusion prevention system](../terms/ips-intrusion-prevention-system.md) (IPS)?

<details> <summary>Show answer</summary>

A security tool that detects and actively blocks malicious activity in real time.

</details>

49. What is [security orchestration](../terms/security-orchestration.md), automation, and response ([SOAR](../terms/security-orchestration-automation-and-response-soar.md))?

<details> <summary>Show answer</summary>

A technology that automates incident response and integrates SOC tools to improve efficiency.

</details>

50. What is the main benefit of security operations metrics and reporting?

<details> <summary>Show answer</summary>

They provide visibility into security performance, helping management make data-driven decisions.

</details>
