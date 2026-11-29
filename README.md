# AI Image Detector

A research prototype for classifying images as real or AI-generated using a spatial CNN branch, a frequency-domain CNN branch, and a fusion classifier.

## Project structure

- `app.py` — FastAPI inference API
- `models/` — spatial, frequency, and fusion model definitions
- `training/` — model training scripts
- `evaluation/` — evaluation and analysis scripts
- `frontend/` — React + Vite user interface
- `results/` — evaluation metrics and plots

## Important limitations

The reported test accuracy is 82% on the project's same-generator-family test split. This does not establish performance on unseen image generators or real-world images. Confidence scores are not calibrated, and out-of-distribution examples may be misclassified. Treat this as an experimental detector, not proof of image authenticity.

## Setup

See the backend and frontend READMEs for setup instructions. Install backend dependencies with `pip install -r requirements.txt`; install frontend dependencies from `frontend/` with `npm install`.

## Model weights and dataset

Large model checkpoints and the dataset are intentionally not included in this repository. Follow the project scripts/documentation to obtain the dataset and place trained weights in the expected `checkpoints/` directory.

## Research and submission notes

See `SUBMISSION_GAPS.md` for items that should be completed before formal submission, including author/team details, contribution statements, AI-use declaration, and bibliography verification.
