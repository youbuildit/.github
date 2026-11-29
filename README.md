# You Build It · GitHub profile

The organization profile lives in [profile/README.md](profile/README.md).
It uses the original organization logo beside a vertically centered name,
a branded banner with technology logos and a pixel-art scene, and links to available public resources.

## Brand assets

- [Original avatar](assets/brand/avatar.png)
- [Social preview](assets/brand/social-preview.png) — 1200 × 630 PNG
- [Outlined SVG](assets/brand/social-preview.svg)
- [Palette and copy](assets/brand/tokens.json)
- [Sources and font license](assets/brand/README.md)

## Check and rebuild

```sh
python3 scripts/check.py
python3 -m venv .venv
.venv/bin/pip install -r assets/brand/requirements.txt
.venv/bin/python assets/brand/build.py --check
```

The export step requires `rsvg-convert` from librsvg. Edit the tokens and run
`.venv/bin/python assets/brand/build.py` to rebuild the SVG, PNG, and checksums.
The validator uses only Python's standard library.

CI and the native check verify asset integrity and local links; they do not
check whether exports match edited sources. Before publication, run
`.venv/bin/python assets/brand/build.py --check` separately with the render
dependencies above, then verify the outgoing commit in isolation:

```sh
flox activate -- python3 scripts/check.py
bellows verify --repository youbuildit/.github --profile native \
  --base origin/main --head HEAD --mode head
```

Retain the passing native receipt for the outgoing commit before pushing or merging.
