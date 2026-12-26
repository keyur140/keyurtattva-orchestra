<p align="center">
  <img src="https://raw.githubusercontent.com/keyur140/keyur140/main/assets/kp26-banner.png" alt="KP26 Research Lab — Keyur Patel" width="720"></p> <p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:6C5CE7,50:0072B2,100:00B894&height=150&section=header&text=KeyurTattva%20Orchestra&fontColor=ffffff&fontSize=46&desc=Structured%20prompt%20conditioning%20for%20full-ensemble%20AI%20music&descSize=15&descAlignY=72" alt="KeyurTattva Orchestra" width="100%"/>
</p>

<p align="center">
  <strong>An official project of KP26 Research Lab</strong><br>
  <sub>Independent AI and music research · London, UK</sub>
</p>

# Orchestral Input Pipeline

[![Zenodo DOI](https://zenodo.org/badge/1440647022.svg)](https://zenodo.org/badge/latestdoi/1440647022)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/keyur140/keyurtattva-orchestra/badge)](https://scorecard.dev/viewer/?uri=github.com/keyur140/keyurtattva-orchestra)
[![tests](https://github.com/keyur140/keyurtattva-orchestra/actions/workflows/tests.yml/badge.svg)](https://github.com/keyur140/keyurtattva-orchestra/actions/workflows/tests.yml)
[![OSF preregistration](https://img.shields.io/badge/OSF%20preregistration-10.17605%2FOSF.IO%2FAMBGF-0072B2)](https://doi.org/10.17605/OSF.IO/AMBGF)

<p align="center">
  <img src="https://img.shields.io/badge/pieces%20generated-1%2C152%20(0%20failed)-6a4ce2?style=for-the-badge" alt="1,152 pieces, 0 failed"/>
  <img src="https://img.shields.io/badge/requests-48%20orchestral-257de0?style=for-the-badge" alt="48 requests"/>
  <img src="https://img.shields.io/badge/generators-3-f47230?style=for-the-badge" alt="3 generators"/>
  <img src="https://img.shields.io/badge/confirmatory%20tests-12%20preregistered-00b894?style=for-the-badge" alt="12 confirmatory tests"/>
  <img src="https://img.shields.io/badge/human%20participants-none-ee7fac?style=for-the-badge" alt="No human participants"/>
</p>
<p align="center">
  <img src="https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/code-MIT-f2a600" alt="Code MIT"/>
  <img src="https://img.shields.io/badge/docs-CC%20BY%204.0-008a17" alt="Docs CC BY 4.0"/>
  <img src="https://img.shields.io/badge/music-CC%20BY--NC%204.0-666666" alt="Music CC BY-NC 4.0"/>
  <a href="https://orcid.org/0009-0008-5261-043X"><img src="https://img.shields.io/badge/ORCID-0009--0008--5261--043X-A6CE39?logo=orcid&logoColor=white" alt="ORCID"/></a>
</p>

**Structured prompt conditioning for full-ensemble AI music generation**: an open,
fully computational, preregistered study package.

**Author:** KEYUR SHAILESHKUMAR PATEL · ORCID [0009-0008-5261-043X](https://orcid.org/0009-0008-5261-043X)
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science,
Brunel University London, UK; (2) KP26 Research Lab (independent), London, UK.
*Conducted independently; not an official Brunel University London project.*
**Contact:** kp26.research.lab@gmail.com

**Reproduce or verify:** see [`REPRODUCE.md`](REPRODUCE.md) (exact commands, model revisions, frozen seeds). Licences and credit: [`NOTICE.md`](NOTICE.md).

Code: MIT licence (`LICENSE`), Copyright (c) 2026 KEYUR SHAILESHKUMAR PATEL. Documents and benchmark: CC BY 4.0 (`LICENSE-DOCS.md`).

**AI assistance statement:** This project was developed by KEYUR SHAILESHKUMAR PATEL with the help of an AI assistant (Claude, by Anthropic) for drafting text, writing and testing code, and literature search. All research decisions, the study design and the final content were chosen and approved by the author, who takes full responsibility for the work.

---

## What it does

You describe a piece in words. The pipeline turns that into a score-like plan, then
generates and measures the music:

1. **Intent parser** reads the ensemble, instruments, mood, key, tempo, form, dynamic shape
   and cultural style.
2. **Orchestrator** gives every instrument a role (melody, harmony, bass, rhythm, colour), a
   register inside its real range, and a balance level.
3. **Conductor layer** plans the sections, the dynamics (pp to fff), which family leads, and
   the articulation and tempo changes.
4. **Prompt compiler** writes the prompt for each model within its word limit, or the
   **MIDI route** writes the score itself.
5. **Evaluation and feedback** measures every piece automatically and, in song mode,
   improves it over several versions.

```mermaid
flowchart LR
    U["🗣️ Your request<br/>in plain words"] --> I["🔎 Intent parser<br/>ensemble, mood, key, form"]
    I --> O["🎻 Orchestrator<br/>roles, registers, balance"]
    O --> C["🎼 Conductor layer<br/>sections, dynamics pp to fff"]
    C --> P["✍️ Prompt compiler"]
    C --> M["🎹 MIDI route<br/>writes the score"]
    P --> G["🎧 MusicGen ·<br/>Stable Audio Open"]
    G --> E["📏 Evaluation<br/>+ feedback"]
    M --> E
    E -. "song mode: better versions" .-> C
    style U fill:#e8f1fc,stroke:#257de0
    style E fill:#e6f7f2,stroke:#00b894
    style C fill:#f0ecfc,stroke:#6a4ce2
```

The full study compares three conditions (plain request, expert prompt, pipeline) on 48
orchestral requests with MusicGen, Stable Audio Open and the MIDI route. It uses automatic
metrics and an open AI audio judge, with no human participants.

## 📊 Results of the registered full run

The preregistered run ([OSF AMBGF](https://doi.org/10.17605/OSF.IO/AMBGF)) made **1,152 pieces with 0 failures** on 30 to 31 October 2026. Full report: [`results/STUDY_RESULTS.md`](results/STUDY_RESULTS.md) and [`report.md`](results/20261030-223515_full_7a8b2b82/report.md).

- **MIDI route:** the score-like plan won 3 of 4 confirmatory tests: prompt adherence (r = 0.96), dynamics accuracy (r = 1.00) and structure (r = 0.77), all significant after Holm correction. Section clarity did not differ significantly.
- **MusicGen and Stable Audio Open:** prompt adherence was slightly **lower** with the pipeline (r = -0.51 for both, significant). Section clarity, dynamics and structure did not change significantly.
- **Closeness to real recordings (FAD):** the pipeline condition had the lowest distance for every generator.
- **Intent parser:** perfect on the 48 study requests (optimistic, because the rules were written with them); on 15 held-out requests, mean family F1 0.703 and form correct 12 of 15.

<p align="center">
  <img src="docs/figures/confirmatory_effects.png" alt="Effect sizes for the 12 preregistered tests: large significant gains for the MIDI route on prompt adherence, dynamics and structure; small significant drops in prompt adherence for MusicGen and Stable Audio Open; other tests not significant" width="90%"/>
</p>
<p align="center">
  <img src="docs/figures/fad.png" alt="Frechet Audio Distance by generator and condition: the pipeline condition is lowest for the MIDI route (0.023 vs 0.098), MusicGen (0.027) and Stable Audio Open (0.011)" width="90%"/>
</p>
<p align="center"><sub>All measures are automatic proxies; no human listeners took part. Figures: <code>python docs/make_readme_figures.py</code>, read from the run's own tables.</sub></p>

## Quick start

You need Python 3.10 or newer (3.11 recommended). On Windows, use `python` where this guide
says `python3`.

```bash
# 1. Install the core (enough for the quick test and the MIDI route)
python3 -m pip install -r requirements.txt

# 2. Check the download is complete and unchanged (before you run anything)
python3 run_all.py verify .

# 3. Check that it works (a few minutes on any computer)
python3 run_all.py check
python3 run_all.py quick
python3 -m pytest -q
python3 run_all.py app      # the browser app (see below)
```

The quick test writes a results folder in `results/`. Open `report.html` inside it. Quick
mode is only a check that the software works; **its numbers are not study results.**

## Adding your keys

```bash
cp .env.example .env      # Windows: copy .env.example .env
```

Then open `.env` and fill in what you need:

| Key | Needed for | Where to get it |
| --- | --- | --- |
| `HF_TOKEN` | Stable Audio Open (gated model) | huggingface.co, Settings, Access Tokens; accept the licence on the model page first |
| `SOUNDFONT_PATH` | Realistic MIDI rendering (optional) | a General MIDI soundfont such as FluidR3_GM.sf2, plus the `fluidsynth` program |
| `SUNO_API_BASE`, `SUNO_API_KEY` | Sung lyrics with words (optional, paid) | your Suno access; Suno has no official public API, so follow its terms |
| `SUNO_PAID_PLAN`, `STABLE_AUDIO_LICENCE_ACCEPTED` | Publish mode with Suno or Stable Audio | set to `yes` only if true; recorded as your declaration |

Never share or upload `.env`.

## Running the full study

```bash
python3 -m pip install -r requirements-models.txt   # PyTorch, transformers, diffusers
python3 run_all.py check                             # confirm GPU, models and keys
python3 run_all.py full
```

- A GPU with at least 16 GB of memory is recommended (the AI judge is a 7-billion-parameter
  model). The full run makes 1,152 pieces and can take many hours. Each run's manifest
  records the real time taken.
- If it stops, continue with `python3 run_all.py full --resume <run-id>`.
- **Do this first (about 10 minutes on a GPU):** a small model check that downloads each
  model once and makes sure every part works on your machine:
  `python3 run_all.py full --requests r01 r10 --seeds 11 --duration 10 --allow-missing --out results/model_check`.
  The AI-model adapters (MusicGen, Stable Audio Open, CLAP, Qwen2-Audio, Qwen2.5) follow the
  libraries' documented interfaces, but they could not be run where this package was built,
  because model downloads were blocked there. If one fails, the log in
  `results/model_check/<run-id>/logs/run.log` shows the exact error.
- Full mode stops if a required part is missing. Add `--allow-missing` to skip it instead.
- On free Google Colab: upload the folder, pick a GPU runtime, then run
  `!pip install -r requirements-models.txt` and `!python run_all.py full --resume <run-id>`
  across sessions.

Before the full run, follow the rigour checklist below.

## The app: KeyurTattva Orchestra Studio

Everything in this package also works from a browser page on your own computer:

```bash
python3 -m pip install -r requirements.txt
python3 run_all.py app            # then open http://127.0.0.1:7860
python3 run_all.py app --share    # on Google Colab: gives a temporary public link
```

| Tab | What you can do |
| --- | --- |
| Dashboard | See songs and runs made, whether AI models, GPU, soundfont and keys are ready |
| Song studio | Describe a piece, choose Explore or Tattva publish, add your lyrics (type, upload) or let AI write them, make 1 to 5 improving versions, play them, see the scores, edit your human-contribution log and download everything |
| Plan preview | See how the request is read, the orchestration, the conductor plan, the planned dynamics curve and the three prompts, before generating |
| Lyrics workshop | Check line by line whether lyrics fit the tempo, save them to `lyrics/`, or write them with the open model |
| Study runner | Run quick or full studies with your choice of generators, seeds and requests, watch the live log, see the tests and download the report |
| Results library | Open any earlier song or run, play its audio, read its report and manifest, verify its SHA-256 hashes, download it as a zip |
| Benchmark | Browse and filter the 48 preregistered requests |
| Setup and keys | Check what is installed, save keys and publish declarations to `.env` |
| About and cite | Author, licences and citation |
| Help | This guide inside the app, with a PDF download |

The app calls the same code as the command line, so every run still writes its manifest,
reports and SHA-256 hashes. It runs one job at a time. **The full step-by-step guide is
`docs/APP_GUIDE.md` (also `docs/app_guide.pdf` and the app's Help tab).** Screenshots are in `docs/screenshots/`.

![Song studio](docs/screenshots/song_results.jpg)

## Song mode: several improving versions of one song

```bash
# Your own lyrics (put the file in lyrics/)
python3 run_all.py song --request "A romantic Bollywood song with lush strings, flute and choir that builds" --lyrics lyrics/my_song.txt

# Let the free open model (Qwen2.5) write the lyrics
python3 run_all.py song --request "..." --write-lyrics --language Hindi --theme "first monsoon rain"

# Sung lyrics with words (needs Suno keys in .env)
python3 run_all.py song --request "..." --lyrics lyrics/my_song.txt --generator suno
```

### Voice notes: sing your tune, or speak your lyrics

```bash
# Sing, hum or whistle a tune: the orchestra plays YOUR melody and harmonises it
python3 run_all.py song --request "..." --voice-tune my_tune.wav

# Speak your lyrics: Whisper types them out and splits them into verses and choruses
python3 run_all.py song --request "..." --voice-lyrics my_words.m4a --voice-language gujarati

# Check a voice note on its own first (writes voice_check/)
python3 run_all.py voice --tune my_tune.wav --words my_words.m4a
```

- **Tune:** pitch tracking (pYIN, librosa) turns the voice note into notes, finds its key
  and tempo, and saves `your_tune.mid`. On the MIDI route the song uses your key and tempo,
  passes your tune between the instrument sections and builds chords under it. With
  `--generator musicgen_melody` the voice note guides the audio model directly (explore mode
  only, as those weights are non-commercial). The table shows `tune_similarity` (0 to 1),
  a rough check of how closely the song follows your tune. It is not part of the score.
- **Words:** Whisper (open weights, MIT licence) runs on your computer, so no voice note is
  uploaded. `transcript.txt` and `lyrics.txt` are saved in the song folder; edit them and
  re-run with `--lyrics` if a word was misheard. Needs `requirements-models.txt`.
- WAV and FLAC work out of the box. For phone recordings (m4a, mp3) install ffmpeg.
- In publish mode the song folder's `HUMAN_CONTRIBUTIONS.md` records "I sang the main tune
  myself" or "I spoke the lyrics myself", with the SHA-256 of your voice note. A tune you
  sang yourself is strong evidence of human authorship.

### Two purposes: explore, or publish as KeyurTattva

```bash
# Explore (default): any model, outputs marked "not cleared for release"
python3 run_all.py song --request "..." --purpose explore --generator musicgen

# Tattva publish: only rights-safe routes, plus a release pack
python3 run_all.py song --request "..." --lyrics lyrics/my_song.txt --purpose publish --generator midi
```

Publish mode allows only the MIDI route, Suno on a paid plan (`SUNO_PAID_PLAN=yes` in `.env`)
and Stable Audio Open under its Community License (`STABLE_AUDIO_LICENCE_ACCEPTED=yes`). It
refuses MusicGen, whose weights are non-commercial, before making anything. It adds
`RELEASE_CHECKLIST.md` (rights status, sound-quality check, steps before release),
`AI_DISCLOSURE.txt` (honest text for distributors) and `HUMAN_CONTRIBUTIONS.md` (yours to
edit, not hashed). Quality is the same as explore mode: same versions, same measures. For a
professional sound with the MIDI route, set `SOUNDFONT_PATH` to a good orchestral soundfont
or load the `.mid` files into a music program with professional orchestral instruments.

- By default it makes **3 versions** with the same seed (`--versions 2` for two).
- After each version it measures the piece and finds what is weak: missing instrument
  families, flat dynamics, unclear sections, or advice from the AI judge. The next version
  starts from the **best version so far** and adds one fix. If a fix makes the score worse,
  it is undone and not tried again. When nothing is left to fix, it tries a fresh take of
  the best plan with a new seed (recorded in the table). So the best version can only stay
  the same or get better.
- The same request, seed and settings always give the identical song (a test checks this).
- Every version is kept. `BEST.txt` names the highest-scoring one, and `song_report.html`
  shows the scores. Later versions are usually better but not always, so the report shows
  the real numbers.
- **Lyrics:** write your own in `lyrics/` (see `lyrics/example_song.txt` for the format with
  `[verse]` and `[chorus]` tags). The tool also checks whether each line fits the tempo.
  Only Suno sings the words. With the open models, the lyrics are saved with the song and
  voices sing wordless lines.

## KeyurTattva showcase: your own songs after every run

After every `quick` or `full` run, the pipeline also makes the 15 KeyurTattva songs in
`config/showcase.yaml` (the author's own song descriptions, the same texts as the held-out
requests), so each run leaves audible proof next to the statistics.

- `quick`: all 15 on the MIDI route, 60 s, 2 versions each, a few minutes on a CPU.
- `full`: all 15 with the main song generator (MusicGen by default), 30 s, 3 versions each.
- Results go to `songs/showcase_<date>_<mode>/` with a `SHOWCASE.md` index (best version and
  score per song) and a `SHA256SUMS` file. The app's Results library lists them too.
- Run it on its own with `python run_all.py showcase` (add `--mode full`, `--songs h15 h13`
  or `--generator midi`), or skip it with `--no-showcase`.
- The showcase is a demonstration only. It never enters the preregistered analysis, and its
  files are marked "Exploration output - not cleared for release". Use publish mode in Song
  studio for a release. An example index is in `examples/showcase_example/`.

## What you get in every results folder

| File | What it is |
| --- | --- |
| `report.html`, `report.md`, `report.pdf` | Results in plain words, tables, tests and limitations |
| `tables/*.csv` | Every score per piece, per request, the hypothesis tests, agreement between measures, parser accuracy and FAD |
| `audio/`, `prompts/`, `specs/` | Every generated file, the exact prompt, and the full plan behind it |
| `manifest.json` | Author, date, config hash, Python and package versions, GPU, model names and revisions, timings |
| `pieces.jsonl`, `logs/run.log` | A record of every generation, including failures |
| `SHA256SUMS` | The SHA-256 hash of every file. Check them with `python3 run_all.py verify results/<run-id>` |

## Measures

| Measure | What it checks | Tool |
| --- | --- | --- |
| Prompt adherence | Does the audio match the request? | CLAP (laion/larger_clap_music) |
| Section clarity | Are the requested instrument families audible, more than ones not requested? | CLAP zero-shot, z-scored per generator |
| Dynamics accuracy | Does loudness over time follow the target dynamic shape? | RMS loudness vs plan, Spearman correlation |
| Structure | Do section changes happen where the target form puts them? | Segmentation, boundary F-measure (+/-2 s), with a chance baseline |
| AI judge | Ratings 1-10 for adherence, orchestration, dynamics, structure and overall | Qwen2-Audio-7B-Instruct, greedy decoding, fixed rubric |
| Cultural similarity | Does it sound like the requested tradition? | CLAP |
| FAD | How close the generated set is to real orchestral recordings | Frechet distance on CLAP embeddings |
| Range violations | Notes outside an instrument's real range (MIDI route) | Orchestration knowledge base |

Statistics: paired two-sided Wilcoxon signed-rank tests per request, Holm correction,
rank-biserial effect sizes and bootstrap 95% confidence intervals. All of this is fixed in
`prereg/OSF_preregistration.md`.

## Rigour checklist before the full run

1. The 15 held-out requests are in `config/heldout_requests.yaml` (written 30 October 2026
   from the author's own song descriptions). Do not change the parser afterwards.
2. Get the frozen FAD reference set: `python run_all.py fetch-reference` downloads 52 orchestral recordings from the MTG-Jamendo dataset (about 3 GB, Creative Commons, non-commercial research use), checks every SHA-256 against `config/fad_reference.tsv` and writes their credits to `data/reference_orchestral/ATTRIBUTION.md`.
3. `prereg/OSF_preregistration.md` is filled in, with the SHA-256 of `config/study.yaml`,
   `config/requests.yaml`, the held-out file and the FAD list. Type the zip's SHA-256 into the
   OSF form, then register it.
4. Run `python3 run_all.py full`. Do not edit the results folder; `verify` will show any change.
5. Report every confirmatory test, including results that do not support a hypothesis.

## Your credit on every output (KeyurTattva)

Every generated WAV and MIDI file carries, inside the file, the notice
"(c) year KEYUR SHAILESHKUMAR PATEL (KeyurTattva)", the licence and the required credit
"Music by KeyurTattva (KEYUR SHAILESHKUMAR PATEL)". Every results and song folder also
gets an `OUTPUT_LICENSE.md`. Change the artist name, licence or credit line once in
`config/study.yaml` under `output_rights`. Choose from `CC-BY-4.0` (free use with credit),
`CC-BY-NC-4.0` (free non-commercial use with credit, with paid licences for commercial use)
or `ARR` (all rights reserved).

A notice cannot create copyright where the law gives none, and it cannot override the AI
model's own terms. `docs/impact.pdf` explains this for the UK, USA and India, and how to
collect royalties.

## Models and their licences

Check each model card before you publish or reuse audio. From my own knowledge (verify these):
MusicGen weights are for non-commercial use (CC BY-NC 4.0); Stable Audio Open 1.0 uses the
Stability AI Community License; Qwen2-Audio and Qwen2.5 are released under their own
licences on Hugging Face; LAION CLAP is open. Suno is a closed, paid service.

## Impact and credit, in plain words

The full version is in **`docs/impact.pdf`** (source: `docs/IMPACT.md`).

- **What is new:** a prompt treated as a score (orchestration, a conductor layer, a prompt
  compiler); an open benchmark of 48 orchestral and cross-cultural requests; a measured
  feedback loop that improves songs over versions; and full provenance with SHA-256
  hashes and preregistration.
- **Who it helps:** creators who want control over orchestral AI music, researchers who need
  a checkable benchmark, and musical traditions (ragas, garba, Bollywood) that AI research
  usually ignores.
- **Credit you can expect as first author:** a public OSF registration and a citable
  software DOI (via Zenodo) are certain once you publish them. A preprint is likely. A
  workshop or late-breaking paper is realistic but not guaranteed, and a main-track paper is
  possible but competitive. Most single-author papers get few citations in the first year.
  The biggest value for a PhD application is proof that you can plan, run and report
  rigorous research. It strengthens an application but does not guarantee an offer.
- **Are you the first?** Not the first to control AI music with structure. Text2Score
  (2026), Music ControlNet (2023) and JASCO (2024) come close and must be cited. Your
  combination looks new: no training, full orchestra with choir and Indian traditions, a
  measured refinement loop, and a preregistered, hashed, rerunnable study. Confirm this with
  a proper literature search before you claim "first".
- **What it does not claim:** it is not a new AI model, and it does not show that AI matches
  human orchestrators. Automatic measures only approximate listening.

## How to cite

Use the "Cite this repository" button on GitHub (from `CITATION.cff`), or:

> PATEL, KEYUR SHAILESHKUMAR (2026). *Orchestral Input Pipeline: Structured Prompt
> Conditioning for Full-Ensemble AI Music Generation* (Version 0.1.0) [Computer software].
> KP26 Research Lab. Zenodo. https://doi.org/10.5281/zenodo.25083189. ORCID https://orcid.org/0009-0008-5261-043X. Conducted independently;
> not an official Brunel University London project.

```bibtex
@software{patel_2026_orchestral_input_pipeline,
  author  = {PATEL, KEYUR SHAILESHKUMAR},
  title   = {Orchestral Input Pipeline: Structured Prompt Conditioning for Full-Ensemble AI Music Generation},
  year    = {2026},
  version = {0.1.0},
  doi     = {10.5281/zenodo.25083189},
  url     = {https://doi.org/10.5281/zenodo.25083189},
  organization = {KP26 Research Lab},
  note    = {ORCID 0009-0008-5261-043X. Conducted independently; not an official Brunel University London project.}
}
```

Software archive (Zenodo): version 0.1.0 is [10.5281/zenodo.25083189](https://doi.org/10.5281/zenodo.25083189); the latest version is always at https://zenodo.org/badge/latestdoi/1440647022

## Folder map

```
run_all.py                 one entry point: app | check | quick | full | song | spec | verify
config/study.yaml          every setting of the study (hashed into each manifest)
config/requests.yaml       the 48-request benchmark with targets
config/heldout_requests.yaml  your held-out requests (write before the full run)
src/orchestra/             the pipeline, generators, metrics, statistics, reports, provenance
lyrics/                    your lyric files (and lyrics/generated/ for tool-written ones)
data/reference_orchestral/ real recordings for FAD (fetch-reference fills it)
config/fad_reference.tsv   the frozen list of FAD reference tracks with SHA-256 and licences
config/showcase.yaml       the 15 KeyurTattva showcase songs made after every run
prereg/                    the OSF preregistration draft
docs/impact.pdf            impact and credit in plain words
docs/APP_GUIDE.md          how to use the app, step by step (also app_guide.pdf)
docs/screenshots/          pictures of the app
tests/                     fast checks: python3 -m pytest -q
DATA_CARD.md, CITATION.cff, LICENSE, LICENSE-DOCS.md
```
