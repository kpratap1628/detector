# Changes from the 18 October proposal — honest scope record

## Proposed direction
The proposal described a broader frequency-anchored and compression-invariant study on GenImage: multiple detector baselines, cross-generator transfer, format-matched controls, JPEG quality sweeps, frequency interventions, repeated seeds and a CoFAD extension.

## What was implemented
- Dataset: TheKernel01/Tiny-GenImage, 1,400 images.
- Model: ResNet-50 spatial branch + FFT-magnitude frequency CNN + fusion MLP.
- Comparison: original and improved fusion checkpoints; a separate initial validation ablation note for ResNet-50, Frequency CNN and Fusion.
- Application extension: FastAPI API and React/Vite image-upload frontend.

## Gates and omissions
The available artifacts do not establish completion of the proposal's full GenImage audit, five-baseline grid, as-shipped/format-matched 4×4 transfer matrix, six-level JPEG sweep, three-seed protocol, frequency band-stop/low-pass/transplant interventions, or CoFAD ablation. Mark these **not completed / dropped**, not passed.

## What changed
The work was narrowed to a smaller end-to-end prototype and spatial–frequency fusion experiment on Tiny-GenImage. This is a substantial scope change, not completion of the full benchmark plan. The team must add the actual reasons for the changes (time, compute, data access or implementation issues); this document does not invent them.

## Honest results
On the recorded 200-image test split from represented generator families, the improved fusion run reports 82.00% accuracy, 79.63% FAKE precision, 86.00% FAKE recall, 82.69% FAKE F1 and ROC-AUC 0.9267. This does not establish unseen-generator generalization. The separate initial ablation note reports validation accuracy of 71.50% ResNet-50, 69.00% Frequency CNN and 80.50% Fusion. Keep these results separate.

## Team completion required
Add the real reason for each scope reduction, gates attempted, evidence/log locations, individual contributions, and signed AI-use declaration. Do not state a gate passed without evidence.
