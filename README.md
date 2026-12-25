# You Build It · GitHub profile

The public organization profile is [profile/README.md](profile/README.md).

This repository contains the **the engineering workbench** brand system: a repository-informed preview, an unchanged organization avatar, original illustration, and an editable nine-panel identity overview.

![You Build It brand overview](assets/brand/brand-overview.png)

## Brand kit

- [Brand guide, evidence, usage, and provenance](assets/brand/README.md)
- [Social preview](assets/brand/social-preview.png) — 1200 × 630 PNG
- [Overview](assets/brand/brand-overview.png) — 1600 × 1120 PNG
- [Palette and copy](assets/brand/tokens.json)
- [Editable build source](assets/brand/build.py)

## Check and rebuild

```sh
python3 scripts/check.py
python3 -m venv .venv
.venv/bin/pip install -r assets/brand/requirements.txt
.venv/bin/python assets/brand/build.py --check
```

The export step requires `rsvg-convert` from librsvg. Edit the tokens and run
`.venv/bin/python assets/brand/build.py` to rebuild previews, overviews, and checksums.
The validator uses only Python's standard library.

This repository uses no hosted CI. The merge check is the Bellows profile `local`
in [.bellows.yml](.bellows.yml), which runs `scripts/check.py` through the Flox
environment and verifies asset integrity and local links. Before publication,
run the render check above, then verify the outgoing commit in isolation:

```sh
flox activate -- python3 scripts/check.py
bellows verify --repository youbuildit/.github --profile local \
  --base origin/main --head HEAD --mode head
```

Retain the passing receipt for the outgoing commit before pushing or merging.

The committed social-preview PNG is also the upload asset for repository-level
social preview settings; those settings are separate from the organization profile.
