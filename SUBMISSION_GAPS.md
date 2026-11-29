# Honest submission status and remaining checks

## Included in the current ZIP
- [x] Team roll numbers: 1024030127 and 1024030517.
- [x] Four-page report; contribution/signature appendix removed at the team's request.
- [x] Ten-slide presentation with both roll numbers.
- [x] Source code, frontend, backend, training/evaluation scripts, figures and recorded result tables included in the ZIP.

## Not established by the available records
- [ ] The team's actual reasons for narrowing the proposal and which gates were attempted. These require the team's own recollection/records; no reasons have been invented.
- [ ] Full reference and reused-code/checkpoint credit audit.
- [ ] A complete public GitHub mirror of every file in the ZIP. The current repository tree is still incomplete; do not claim it contains every package file.
- [ ] Fresh-clone end-to-end run on another machine. This has not been verified.
- [ ] Exact reproducibility of historical metrics. The training scripts do not fully set and record all Python, NumPy and PyTorch random seeds.

## Scope and metric caveats
The implementation is a Tiny-GenImage ResNet-50 + FFT fusion prototype, not the full proposed CoFAD/GenImage benchmark. The test split contains generator families also represented in training, so it is not generator-held-out evaluation. The dataset and trained checkpoint are excluded from the ZIP. Recorded runs in the CSV files are distinct and must not be merged.

## Declaration note
The contribution/signature appendix was removed at the team's request. This package therefore makes no signed declaration about individual contributions. AI assistance was used for explanations, debugging/code assistance, and drafting/editing documentation and presentation content; the team remains responsible for reviewing and verifying all submitted material. Follow any separate course-required declaration process if one is mandatory.
