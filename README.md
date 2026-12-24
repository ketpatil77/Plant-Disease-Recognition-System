# Plant Disease Recognition System

Farmer-oriented Flask and PyTorch application for crop disease detection, local guidance, and report generation. Built for practical use with image upload, prediction flow, Marathi-ready UX, weather context, and offline-friendly startup path.

## What It Does

- Accepts plant leaf images and runs disease prediction through local model inference.
- Returns disease label, confidence, and guidance for next action.
- Adds local weather context and market-oriented support data.
- Generates downloadable reports for field use and follow-up.
- Supports simple Windows startup through `START.bat`.

## Documentation

- [Architecture overview](docs/architecture.md)

## Core Stack

- Python
- Flask
- PyTorch
- Pillow
- NumPy

## Project Structure

```text
Plant-Disease-Recognition-System/
  app.py
  backend/
  models/
  static/
  templates/
  uploadimages/
  START.bat
  requirements.txt
```

## Run Locally

Use Python 3.11 (the version used by CI) and Git LFS for the bundled
checkpoint. From a Git clone:

```bash
git lfs install
git lfs pull --include="models/plant_disease_model_1_latest.pt"
python scripts/check_checkpoint.py
python -m pip install -r requirements.txt
```

The checkpoint is about **201 MiB** (210,409,423 bytes). GitHub's Download ZIP
includes only the small LFS pointer by default; the repository's archive
settings determine whether it also contains the weights. If the preflight
reports a pointer, use a Git clone with LFS or set `MODEL_PATH` to a trusted
local compatible checkpoint. The app itself does not download weights.

Start app:

```bat
START.bat
```

Manual fallback:

```bash
python app.py
```

Default local URL:

```text
http://127.0.0.1:5000
```

After starting, open [the local health endpoint](http://127.0.0.1:5000/api/health).
Inference is ready when `ok` is `true` and `startup_error` is `null`. The
preflight checks the local file, not PyTorch compatibility or model accuracy.

## Product Value

- Turns raw model output into usable guidance for farmers.
- Keeps workflow simple for local laptop deployment.
- Extends disease prediction with weather and report context instead of one-screen classification only.

## Current Repo Notes

- Main entrypoint: `app.py`
- Startup helper: `START.bat`
- Inference and service logic: `backend/`
- Model asset expected locally; repo does not auto-download it
