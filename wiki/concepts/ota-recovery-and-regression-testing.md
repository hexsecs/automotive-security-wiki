---
uid: 5cc9dffe-5b48-4243-8c67-2a68f7fc1662
title: OTA Recovery and Regression Testing
created: 2026-12-07
updated: 2026-12-07
type: concept
tags: [research, synthesis, ota]
sources:
- wiki/sources/friday-patchlings.md
- wiki/sources/friday-crisp.md
- wiki/sources/friday-dacer.md
- wiki/sources/sae-2026-36-0590-commercial-vehicle-ota.md
confidence: medium
summary: Separate update authorization, interrupted-install recovery, safety regression, and runtime recovery evidence for constrained automotive ECUs.
---

# OTA Recovery and Regression Testing

Signed metadata and a valid image establish an authorization claim, not proof that a vehicle can recover from interrupted installation or operate safely after activation. Treat authenticity, availability, safe state, and compatibility as separate acceptance dimensions.

## Research evidence

- **Constrained storage.** Patchlings explores an A/B-equivalent recovery strategy for single-bank ECUs. Treat the retained baseline and patch region as part of the recovery case, not as a substitute for secure update metadata or a deployed safety certification. ^[sources/friday-patchlings.md]
- **Regression selection.** CRISP prioritizes safety regression cases for cyber-physical software changes. Its prioritization evidence does not validate cryptographic authenticity, rollback authorization or supply-chain provenance. ^[sources/friday-crisp.md]
- **After activation.** DACER explores runtime attestation and coordinated repair. Distinguish that prototype from installation recovery, and test repair authorization, safe vehicle states and availability assumptions separately. ^[sources/friday-dacer.md]
- The [SAE bus OTA paper](../sources/sae-2026-36-0590-commercial-vehicle-ota.md) treats parameter campaigns as a distinct update class and proposes criticality-based planning for legacy CAN fleets. Review authorization and backup evidence for parameter changes as part of the retrofit. The public abstract describes the framework.

## Verification boundaries

For a candidate implementation, document authorized versions, interruption points, retained last-known-good state, safety-relevant regressions, evidence of recovery, and who controls reactivation. Compare [[concepts/vehicle-trust-anchors]] and [[concepts/automotive-tara]].

## Briefing trail

- [[briefings/automotive/friday/2026/08/2026-08-14|August 14: constrained-ECU updates]]
- [[briefings/automotive/friday/2026/08/2026-08-28|August 28: runtime attestation and repair]]
- [[briefings/automotive/friday/2026/10/2026-10-30|October 30: OTA regression testing]]
