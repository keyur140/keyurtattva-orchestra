# NOTICE

Orchestral Input Pipeline, an official project of KP26 Research Lab
Copyright (c) 2026 KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
Contact: kp26.research.lab@gmail.com
*Conducted independently; not an official Brunel University London project.*

KP26 Research Lab is an independent research name used by the author. It is not a registered company.

## Licences in this repository

| Part | Licence | File |
|---|---|---|
| Source code | MIT | `LICENSE` |
| Documents, benchmark requests and results | CC BY 4.0 | `LICENSE-DOCS.md` |
| Generated music (audio and MIDI), credited to "KeyurTattva (KEYUR SHAILESHKUMAR PATEL)" | CC BY-NC 4.0 | `LICENSE-DOCS.md`, and `OUTPUT_LICENSE.md` in each output folder |

When you reuse this work, keep this notice and credit the author by name. The "How to cite" section of `README.md` and `CITATION.cff` give the exact citation.

## Third-party models

This code downloads and uses third-party open-weight models. They are not included in this repository, and each one stays under its own licence:

| Model | Licence |
|---|---|
| `facebook/musicgen-medium` | CC BY-NC 4.0 |
| `stabilityai/stable-audio-open-1.0` | Stability AI Community License |
| `laion/larger_clap_music` | Apache 2.0 |
| `Qwen/Qwen2-Audio-7B-Instruct` and `Qwen/Qwen2.5-7B-Instruct` | Apache 2.0 |

Licences can change, so check each model card before you reuse a model or its outputs. See also "Models and their licences" in `README.md`.

## Integrity

`SHA256SUMS` lists the SHA-256 hash of every file. To check them, run `python3 run_all.py verify .`. `REPRODUCE.md` explains how to repeat the study.
