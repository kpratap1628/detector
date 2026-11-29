# UCS532 P40 — AI-Generated Image Detection

**Team roll numbers:** 1024030127 and 1024030517

## Implemented scope
This project contains a Tiny-GenImage binary classifier using a spatial ResNet-50 branch, an FFT-frequency CNN branch, a fusion classifier, a FastAPI inference backend and a React/Vite interface. It is **not** a completed implementation of the broader CoFAD/GenImage proposal. See [CHANGES_FROM_PROPOSAL.md](CHANGES_FROM_PROPOSAL.md).

## Dataset and evaluation
Dataset: [TheKernel01/Tiny-GenImage](https://huggingface.co/datasets/TheKernel01/Tiny-GenImage). Recorded subset: 1,400 images (1,000 train, 200 validation, 200 test), balanced real/fake. Fake families: ADM, BigGAN, GLIDE, Midjourney, SD15, VQDM and Wukong. Generator families in the test split also occur in training; this is **not** a generator-held-out evaluation.

## Recorded main results
The improved fusion checkpoint is recorded at 82.00% accuracy, 79.63% FAKE precision, 86.00% FAKE recall, 82.69% FAKE F1 and 0.9267 ROC-AUC on the 200-image test split. Confusion matrix (actual rows REAL/FAKE; predicted columns REAL/FAKE): `[[78,22],[14,86]]`. Original fusion: 81.00% accuracy, 81.00% precision/recall/F1 and 0.9171 ROC-AUC. Distinct CSV runs must not be combined. The separate ablation note lacks detailed branch-level logs/checkpoint hashes.

## Install and run
```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
bash run_all.sh
```
The pipeline requires internet, disk space and compatible PyTorch/torchvision wheels. A fresh-clone end-to-end run has not been verified. Historical training does not fully control all random seeds, so exact reproduction is not established. To launch the app after a compatible local checkpoint exists: `python3 app.py`; in another terminal: `cd frontend && npm install && npm run dev`.

## Limitations and honest status
Small dataset; generator families shared across splits; no controlled unseen-generator benchmark; softmax scores uncalibrated; informal external checks included failures; full proposed GenImage/CoFAD gates not completed. The dataset and trained checkpoint are not included. The team's actual reasons for narrowing the proposal and the full reference/credit audit are not established in the available records. The public repository has not yet been verified to contain every file from the submission ZIP.

AI assistance was used for explanations, debugging/code assistance, and drafting/editing documentation and presentation content. The team must review and verify all submitted material and follow any course-required declaration process. The contribution/signature appendix is omitted from the report at the team's request.
