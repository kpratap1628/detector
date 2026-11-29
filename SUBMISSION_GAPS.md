# Submission handoff — items to complete before formal submission

1. Replace author/team placeholders in the report and slides.
2. Add a truthful contribution statement agreed by the team.
3. Review the AI-use declaration against actual use and course rules.
4. Verify the bibliography and citation format.
5. Confirm the ablation table against committed logs/checkpoints.
6. Add fixed random seeds and rerun if reproducibility is required.
7. Dataset, processed images, model checkpoints, virtual environment and node_modules are intentionally excluded.
8. `run_all.sh` requires dataset access and dependencies; it is not an offline demo.

## Reported evaluation
Improved Fusion: accuracy 82.00%, precision (FAKE positive) 79.63%, recall (FAKE positive) 86.00%, F1 82.69%, ROC-AUC 0.9267. Test set: 200 images, balanced 100 REAL / 100 FAKE. Confusion matrix (actual rows REAL, FAKE; predicted columns REAL, FAKE): [[78,22],[14,86]].

## Scope caveat
The test split includes fake-generator families also represented in training. This is not a held-out-generator evaluation. External examples are qualitative spot checks, not a controlled external test set.
