# UCS532 Project — AI-Generated Image Detection

> **Scope notice:** This repository contains the implemented Tiny-GenImage spatial–frequency fusion prototype. It is not a completed implementation of the broader CoFAD/GenImage proposal. See [CHANGES_FROM_PROPOSAL.md](CHANGES_FROM_PROPOSAL.md). Do not claim held-out-generator robustness.

## Problem
Binary classification of images as REAL or AI-generated (FAKE).

## Dataset
Hugging Face: https://huggingface.co/datasets/TheKernel01/Tiny-GenImage

Recorded subset: 1,400 images — train 1,000 (500 real, 500 fake), validation 200 (100/100), test 200 (100/100). Fake families: ADM, BigGAN, GLIDE, Midjourney, SD15, VQDM and Wukong. Test includes generator families also represented in training; it is **not** generator-held-out.

## Method implemented
- Spatial stream: ImageNet-pretrained ResNet-50, 2,048 features.
- Frequency stream: grayscale → 2-D FFT → centred log-magnitude spectrum → CNN, 256 features.
- Fusion: concatenate 2,304 features; MLP classifier.
- Application: FastAPI backend and React/Vite upload frontend.

## Recorded results
The checkpoint comparison reports 82.00% accuracy, 79.63% FAKE precision, 86.00% FAKE recall, 82.69% FAKE F1 and 0.9267 ROC-AUC on the 200-image test split. Confusion matrix (actual rows REAL, FAKE; predicted columns REAL, FAKE): `[[78,22],[14,86]]`.

A separate earlier ablation note reports validation accuracy of 71.50% (ResNet-50), 69.00% (Frequency CNN), and 80.50% (Fusion). These are validation results, not test results. Earlier fusion test figures in that note refer to a distinct run and must not be mixed with the improved checkpoint comparison.

## Hardware and runtime
Recorded development environment: macOS on Apple Silicon, Python 3.13, PyTorch with MPS acceleration. Runtime varies by hardware, package builds, data download and training. Original logs do not provide a reliable wall-clock runtime or full hardware specification; do not invent one.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

## Reproduce training and evaluation
```bash
bash run_all.sh
```
Downloads Tiny-GenImage, verifies and preprocesses it, trains the improved fusion model, then evaluates it. Requires internet access and compatible PyTorch/torchvision packages; it may take substantial time and disk space. Saved CSVs/figures are historical outputs, not proof that a fresh run reproduces identical metrics. The historical generalized training script did not use a complete fixed-seed protocol, so exact reproduction is not guaranteed.

## Run the web app
After training creates the local checkpoint:
```bash
python3 app.py
```
In another terminal:
```bash
cd frontend
npm install
npm run dev
```
Backend: `http://127.0.0.1:8000`; API docs: `http://127.0.0.1:8000/docs`.

## Results and limitations
See `results/` for recorded CSVs, histories and figures. Softmax outputs are not calibrated probabilities. Informal external examples included false negatives; no controlled external benchmark is claimed. Small data, shared generator families across splits and distribution shift limit conclusions.

## Reused work and credits
Dataset: TheKernel01/Tiny-GenImage. Spatial backbone: torchvision ResNet-50 with ImageNet pretrained weights. Frameworks include PyTorch, torchvision, FastAPI, React, Vite, scikit-learn, NumPy, pandas, Pillow and Matplotlib. Cite any additional baseline code/checkpoints actually reused. Relevant papers are listed in the report; verify full bibliographic details.

## Team contributions
**Must be completed by the team before submission.** Enter each member's actual work; do not invent contributions.

## AI assistance declaration
**Must be confirmed and signed by the team.** State actual use of AI tools according to course policy. Do not copy a declaration that is not true.
