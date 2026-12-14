# How to reproduce this study

**Project:** Orchestral Input Pipeline (version 0.1.0), an official project of KP26 Research Lab
**Author:** KEYUR SHAILESHKUMAR PATEL · ORCID https://orcid.org/0009-0008-5261-043X
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) KP26 Research Lab (independent), London, UK.
*Conducted independently; not an official Brunel University London project.*
**Preregistration:** https://doi.org/10.17605/OSF.IO/AMBGF
**Archived release (Zenodo):** https://doi.org/10.5281/zenodo.25083189

This file gives everything you need to check or repeat the registered run without contacting the author.

## 1. Check that the files are unchanged

```bash
python3 run_all.py verify .
python3 run_all.py verify results/20261030-223515_full_7a8b2b82
```

Every file is listed with its SHA-256 hash in `SHA256SUMS`. `verify` reports any file that was changed.

## 2. Frozen inputs

| Input | File | SHA-256 |
|---|---|---|
| Study configuration | `config/study.yaml` | `7a8b2b82226ba1fe0b6ebe6120b84108140d8ad4df0a166e24f1cc3137a80a1a` |
| 48 study requests | `config/requests.yaml` | `78b651e6688c6520c115aa3448807a3faaf9803ee6078ecc7780dc60f1f6266c` |
| 15 held-out requests | `config/heldout_requests.yaml` | `22e9fec7d5edeeb34755775f011baf8464b86f995c2a7783941e1ecb5a42b3ad` |
| Released package | `orchestra-pipeline-0.1.0.zip` (on OSF) | `8ae62267f0f0ecaec4c5f72da3af7a89d81aeafdfc99f880f12149c08d9ff0d8` |

**Frozen seeds:**
- Generation seeds: 11, 22 and 33.
- Bootstrap seed: 20261027, with 10,000 resamples.
- Quick mode and song mode use seed 11.

## 3. Open-weight models (exact versions)

| Role | Hugging Face model | Revision (commit) used in the registered run |
|---|---|---|
| Generator | `facebook/musicgen-medium` | `d3bd7b00761b78ad7a8a05145ee31e7832e9916c` |
| Generator | `stabilityai/stable-audio-open-1.0` | not recorded by the run (latest on 2026-10-30) |
| Generator | MIDI route (rule-based, built into this repo) | this repository |
| Text-audio score | `laion/larger_clap_music` | `a0b4534a14f58e20944452dff00a22a06ce629d1` |
| AI judge | `Qwen/Qwen2-Audio-7B-Instruct` | `0a095220c30b7b31434169c3086508ef3ea5bf0a` (greedy decoding, rubric v1) |
| Lyrics (song mode only) | `Qwen/Qwen2.5-7B-Instruct` | not part of the registered study |

Note: the post-study calibration found that `laion/larger_clap_music` does not separate matching from non-matching text and audio (AUC 0.495). Measures based on CLAP carry no information. See `results/STUDY_RESULTS.md`.

## 4. Environment of the registered run

- **Hardware:** 1 × NVIDIA A100 80GB PCIe, CUDA 12.8.
- **System:** Python 3.12.3 on Linux x86_64.
- **Key packages:** torch 2.8.0+cu128, transformers 4.57.6, diffusers 0.39.0, accelerate 1.15.0, numpy 2.1.2, scipy 1.18.1, pandas 3.1.0, librosa 1.0.0.
- **Full list:** `results/pod_pip_freeze.txt` and `requirements-lock.txt`.

## 5. Exact commands

```bash
# 1. Get the registered version
git clone https://github.com/keyur140/keyurtattva-orchestra
cd keyurtattva-orchestra

# 2. Install (Python 3.12 recommended)
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements-lock.txt      # or: pip install -r requirements-models.txt
pip install transformers==4.57.6          # version used in the run (see results/DEVIATIONS_NOTES.txt)

# 3. Fast check on a CPU (MIDI route only, about 1 minute)
python3 run_all.py quick
python3 -m pytest -q tests

# 4. Full registered study (GPU, about 1,152 pieces)
python3 run_all.py full
python3 run_all.py verify results/<new-run-id>
```

GPU sampling is not bit-for-bit deterministic across different hardware and driver versions. Audio files may therefore differ slightly from the registered run, but the statistics should agree within normal variation. The MIDI route is deterministic.

## 6. What to compare

| What | Where |
|---|---|
| Registered results | `results/STUDY_RESULTS.md` |
| Per-piece scores | `results/20261030-223515_full_7a8b2b82/pieces.jsonl` |
| Deviations from the preregistration | `results/DEVIATIONS_NOTES.txt` |
| Run record | `results/RUN_RECORD.md` |
