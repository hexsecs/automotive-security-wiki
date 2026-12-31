---
uid: 01a1ff09-f9e8-7fc7-a0ed-d7b5c3369407
title: In-Vehicle IDS Evaluation
aliases:
- "CAN IDS"
- "vehicle IDS"
- "intrusion detection"
created: 2026-11-21
updated: 2026-12-31
type: concept
tags:
- research
- synthesis
- canarchy
sources:
- wiki/sources/pastech-28-tara-can-ids-2026-12-25.md
- wiki/sources/arxiv-2612-16775-doip-ids-2026-12-10.md
- wiki/sources/arxiv-2611-26094-phantomasq-can-masquerade-2026-11-19.md
- wiki/sources/canmentor-large-small-model-collaboration-2026-11-05.md
- wiki/sources/arxiv-2611-20812-cybersecurity-dataset-observatory-2026-11-16.md
- wiki/sources/arxiv-2611-20293-model-free-stealthy-vehicle-attack-2026-11-15.md
- wiki/sources/deep-defence-on-wheels-dual-ids-in-vehicle-network-security-2026-10-05.md
- wiki/sources/mids-detecting-stealthy-masquerade-and-tampering-attacks-on-can-bus-via-bidirectional-mamba-2026-06-17.md
- wiki/sources/vehicular-edge-ids-post-quantum-cryptography-2026-11-19.md
- wiki/sources/friday-cross.md
- wiki/sources/friday-structcan.md
- wiki/sources/friday-autohack.md
- wiki/sources/friday-xspur.md
- wiki/sources/friday-twin.md
- wiki/sources/friday-physicalcan.md
- wiki/sources/friday-canbench.md
- wiki/sources/friday-candle.md
confidence: medium
contested: false
contradictions: []
summary: In-vehicle intrusion detection benchmarks need dataset, testbed, and deployment context before their results can be generalized.
---

# In-Vehicle IDS Evaluation

## Definition
In-vehicle intrusion detection systems (IDS) watch CAN and automotive Ethernet traffic for injected, replayed or substituted messages. This note is about how to judge IDS claims: what the benchmarks measure, what they leave out, and what evidence a real deployment needs.

## What the archive shows
- **Detectors are getting better at quiet attacks.** PhantoMasq represents CAN traffic as message-sequence graphs with signal-behavior features and classifies five masquerade attack types, reporting mean AUC-ROC of 0.831 to 0.999 on the ROAD dataset under a split designed to avoid overlapping windows. ^[sources/arxiv-2611-26094-phantomasq-can-masquerade-2026-11-19.md] MIDS earlier treated masquerade and tampering as joint identifier-and-payload sequence modeling. ^[sources/mids-detecting-stealthy-masquerade-and-tampering-attacks-on-can-bus-via-bidirectional-mamba-2026-06-17.md]
- **Deployment patterns are emerging.** CANMentor keeps inference local and distills from a cloud teacher under a latency bound. ^[sources/canmentor-large-small-model-collaboration-2026-11-05.md] Deep Defence on Wheels co-deploys quantized supervised and unsupervised models on an FPGA/SoC. ^[sources/deep-defence-on-wheels-dual-ids-in-vehicle-network-security-2026-10-05.md]
- **Public evidence for vehicle networks is thin.** The Cybersecurity Dataset Observatory catalogs 234 network-traffic datasets across 14 domains and finds limited public evidence for V2X and other vehicular networks, with many datasets shipping only processed records. ^[sources/arxiv-2611-20812-cybersecurity-dataset-observatory-2026-11-16.md]
- **Adaptive attackers can stay under thresholds.** A model-free false-data-injection attack kept attack-period alarm rates below 2.4% at a matched 1% false-alarm point across the monitors it was tested against. ^[sources/arxiv-2611-20293-model-free-stealthy-vehicle-attack-2026-11-15.md]

- **Benchmark hygiene can change the deployment decision.** A vehicular edge study removed label and identity fields, de-duplicated records, and split VeReMi NextGen by sender. CICIoV2024 retained 694 unique records on the selected raw CAN fields, and the authors did not validate across vehicles or chronologically. The study also evaluates detector and post-quantum cryptography choices under a shared deadline and bandwidth budget. Its embedded timing estimates should be checked on the target gateway under representative load. ^[sources/vehicular-edge-ids-post-quantum-cryptography-2026-11-19.md]

## Dataset and testbed transfer
- Cross-dataset comparisons and the VehicleSec structural-gap poster show why matching feature names is not enough: vehicle, message-ID space, timing and trace composition can differ materially. Report vehicle- and time-separated splits, false alarms under normal load, and confidence intervals rather than pooling unlike corpora. ^[sources/friday-cross.md] ^[sources/friday-structcan.md]
- AutoHack contributes a real-vehicle, multi-bus dataset; a physical CAN bench tests implementation latency under an explicit setup. Neither alone establishes operational fleet performance. Record evaluation environment and resource cost alongside scores. The CANDLe conference record is a reproducibility lead, not evidence that this wiki reran it. ^[sources/friday-autohack.md] ^[sources/friday-physicalcan.md] ^[sources/friday-canbench.md] ^[sources/friday-candle.md]
- Powertrain digital twins can formalize consistency across measurements, while X-SPUR looks at Automotive Ethernet protocol context. Compare their evaluation conditions, not their headline accuracy, before drawing any common deployment conclusion. ^[sources/friday-twin.md] ^[sources/friday-xspur.md]

- The [DoIP hardware-in-the-loop preprint](../sources/arxiv-2612-16775-doip-ids-2026-12-10.md) warns that packet-level folds may share correlated traffic from one execution. Split by diagnostic session or test run and report recall by scenario before treating the benchmark as evidence of generalization.

Use [Automotive CAN](automotive-can.md) to pin down what messages and interfaces a study actually observes. Place that scope in [TARA](automotive-tara.md) before treating detection as coverage for a vehicle-level risk.

The [Anadolu Isuzu design](../sources/pastech-28-tara-can-ids-2026-12-25.md) traces the set of CAN messages monitored by a timing-based IDS to threat analysis results. Check coverage of timing-preserving misuse separately and use target-gateway measurements to validate detection and resource use.

## Evidence checklist
Before comparing or adopting an in-vehicle IDS result, record:
- Dataset provenance, and whether raw traffic (not only processed features) is available
- How train and test windows are split, which label or identity fields are excluded, and how many distinct records remain after de-duplication
- Vehicle-specific identifiers, timing drift and ECU changes
- Replay, coordinated and adaptive attacks, not only the published attack set
- Latency, false-positive rate in normal driving, and what happens when an alarm fires
- Behavior when the cloud or teacher model is unavailable, for hybrid designs

## Open questions
- Every detector result in this archive is author-reported on benchmarks; none has independent replication on production vehicles.

## Briefing trail
- [[briefings/automotive/2026/11/2026-11-08|8 Nov 2026]]: CANMentor
- [[briefings/automotive/2026/11/2026-11-18|18 Nov 2026]]: model-free stealthy attack
- [[briefings/automotive/2026/11/2026-11-20|20 Nov 2026]]: PhantoMasq, Dataset Observatory
- [[briefings/automotive/2026/11/2026-11-24|24 Nov 2026]]: V2X survey; apply this checklist to candidate V2X detectors

## Related pages
- [[concepts/can-masquerade-attacks|CAN Masquerade Attacks]]
- [[concepts/automotive-can|Automotive CAN]]
- [[concepts/automotive-tara|Automotive TARA]]
- [[concepts/vehicle-data-privacy|Vehicle Data Privacy]]
- [[concepts/v2x-security|V2X Security]]
