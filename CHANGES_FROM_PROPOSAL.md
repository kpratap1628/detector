# Changes from the 18 October proposal — honest scope record

## Proposed direction
The proposal described a broader frequency-anchored and compression-invariant study on GenImage: multiple detector baselines, cross-generator transfer, format-matched controls, JPEG quality sweeps, frequency interventions, repeated seeds and a CoFAD extension.

## Work actually included
- Tiny-GenImage subset: 1,400 images (1,000 train, 200 validation, 200 test).
- Spatial branch: ImageNet-pretrained ResNet-50.
- Frequency branch: grayscale 2-D FFT log-magnitude spectrum and CNN.
- Fusion classifier, FastAPI inference backend and React/Vite frontend.
- Recorded comparison of original and improved fusion checkpoints, plus a separate initial validation ablation note.

## Proposal gates not evidenced as complete
The available artifacts do not establish completion of the full GenImage audit, five-baseline grid, as-shipped/format-matched 4×4 transfer matrix, six-level JPEG sweep, three-seed protocol, frequency band-stop/low-pass/transplant interventions, or CoFAD ablation. These should be described as not completed/dropped, not passed.

## What changed
The work was narrowed to a smaller end-to-end prototype and spatial–frequency fusion experiment on Tiny-GenImage. This is a substantial scope change, not completion of the full benchmark proposal. The available records do not state the team's actual reasons for narrowing the work or which gates were attempted. Those details remain unverified and should not be guessed.

## Honest result statement
The main recorded checkpoint comparison reports 82.00% accuracy, 79.63% FAKE precision, 86.00% FAKE recall, 82.69% FAKE F1 and 0.9267 ROC-AUC on a 200-image test split drawn from generator families also represented in training. This does not establish unseen-generator generalization. A separate initial ablation note reports validation accuracy 71.50% ResNet-50, 69.00% Frequency CNN and 80.50% Fusion; its earlier test run is a different experiment.
