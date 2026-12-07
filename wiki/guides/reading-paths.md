---
uid: 26212080-1c62-4de7-90d4-ca06896ef459
type: synthesis
title: "Start with a question: automotive security reading paths"
summary: Find recent research, official requirements, defensive comparisons, or the evidence behind a claim across automotive security.
created: 2026-12-07
updated: 2026-12-07
sources:
- url: https://www.iso.org/standard/70918.html
  retrieved: 2026-12-07
- url: https://unece.org/transport/vehicle-regulations-wp29/standards/addenda-1958-agreement-regulations-141-160
  retrieved: 2026-12-07
- wiki/sources/deep-defence-on-wheels-dual-ids-in-vehicle-network-security-2026-10-05.md
- wiki/sources/friday-patchlings.md
---

# Start with a question: automotive security reading paths

## What changed?

Use the [daily briefing archive](../briefings/automotive/index.md) to find dated advisories, research, and fixes. The [Friday research archive](../briefings/automotive/friday/index.md) is the better starting point for papers and longer-lived engineering implications. Start with the original item in a briefing, then follow its durable note for context that may have changed since publication.

## Which document sets the requirement?

Use the [official ISO/SAE 21434:2021 catalogue entry](https://www.iso.org/standard/70918.html) to identify the published cybersecurity engineering standard. The [TARA note](../concepts/automotive-tara.md) connects risk assessment to controls and verification; neither the note nor the catalogue entry substitutes for the normative clauses.

Find UN Regulations Nos. 155 (cybersecurity and its management system) and 156 (software updates and their management system) in the [official UNECE register](https://unece.org/transport/vehicle-regulations-wp29/standards/addenda-1958-agreement-regulations-141-160). Verify the applicable amendment series, market, and vehicle category before treating a requirement as binding. A technical paper or component certification does not establish vehicle type approval.

## Which defense answers my question?

- **What the network and its gateways can enforce:** [Automotive CAN](../concepts/automotive-can.md) and [TARA](../concepts/automotive-tara.md) for mapping protections to interfaces. A cryptographic check on one interface does not establish authorization on every diagnostic or backend path.
- **Whether observed traffic can flag suspicious behavior:** [In-vehicle IDS evaluation](../concepts/in-vehicle-ids-evaluation.md) for representative data, operating conditions, and reporting latency. Detection is not prevention; a paper's benchmark is not a fleet validation.
- **Where identity or integrity evidence originates:** [Vehicle trust anchors and cryptography](../concepts/vehicle-trust-anchors.md) for architectural and key-management boundaries. A hardware root of trust does not prove that an interrupted update is recoverable.
- **Whether a vehicle remains recoverable after a software change:** [OTA recovery and regression testing](../concepts/ota-recovery-and-regression-testing.md) for interruption, compatibility, and regression evidence. A successful verification or installation does not establish safe behavior after activation.

## What supports this claim?

- **Network detection:** Start at [IDS evaluation](../concepts/in-vehicle-ids-evaluation.md), then follow the [dual-IDS evidence record](../sources/deep-defence-on-wheels-dual-ids-in-vehicle-network-security-2026-10-05.md) to identify the original study and what results the authors reported. Do not carry its measurements over to a different target without comparable conditions.
- **Diagnostic changes:** Follow the [December 5 briefing](../briefings/automotive/2026/12/2026-12-05.md) to the paper on downstream effects of component changes. The example is modeled, not a demonstrated vehicle outcome. Use [TARA](../concepts/automotive-tara.md) to ask which downstream function and control need verification.
- **Update and hardware boundaries:** Read the [OTA recovery note](../concepts/ota-recovery-and-regression-testing.md) beside the [trust-anchor note](../concepts/vehicle-trust-anchors.md). The [Patchlings evidence record](../sources/friday-patchlings.md) supports a constrained-ECU recovery research example; it does not prove secure-boot or type-approval conformance.
