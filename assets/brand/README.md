# You Build It brand kit

![You Build It nine-panel brand system](brand-overview.png)

## Idea and repository evidence

Build the real thing. The challenge repositories include command-line tools, data parsers, and networking projects. The banner turns “You build it.” into a roll of real challenges, above the platform’s “Less watching. More building.” promise.

Reviewed on 2026-11-29: [Platform](https://github.com/youbuildit/youbuildit.dev), [examples](https://github.com/youbuildit/youbuildit-examples), and [feedback](https://github.com/youbuildit/youbuildit-feedback).

## Identity

Keep the existing organization avatar unchanged, including its proportions and colors. The avatar is the identity mark; the illustration is a supporting visual, not a replacement logo. Leave at least one quarter of the avatar width as clear space. The profile uses a 40 px avatar; use 48 px or larger for standalone applications when possible. Do not redraw the logo from the generated illustration.

**Promise:** Less watching. More building.

**Core idea:** Understand it by making it.

**Audience:** For engineers who learn by making things.

## Color

| Role | Hex |
| :--- | :--- |
| background | `#28332C` |
| foreground | `#F5F8F1` |
| muted | `#B9C7BD` |
| rule | `#4A5B50` |
| primary | `#A5D6B9` |
| surface | `#1F2822` |

These are the You Build It site’s colors. Use foreground for main copy, muted for supporting copy, and primary for small highlights. Rules and surfaces separate areas; they are not text colors. The unchanged avatar and illustration may contain additional legacy or material colors. The palette is a layout system, not a requirement to recolor the logo.

## Typography and layout

Geist is the primary face. Use weight 550–600 for headings, 400–500 for supporting copy, and short uppercase labels for navigation or detail. Font source and its SIL Open Font License are retained in [fonts/](fonts/). The banners and social preview are flat images and the overview outlines its lettering, so viewers need no installed fonts.

The banner is 1692 × 818, and phones get their own taller drawing so the lettering stays readable. The social preview is 1200 × 630, with a minimum 32 px copy safety margin. The overview is 1600 × 1120 with a 3 × 3 grid. Keep the organization name readable at thumbnail sizes and repeat the core palette across all applications. Use the PNGs for GitHub and sharing, and the overview SVG for resizing.

## Voice

Speak directly to the builder. Focus on understanding working software, choosing an approach, and owning the code. Avoid invented completion metrics or unsupported course and pricing claims.

## Visual direction

“You build it.” in large white letters on dark green, with the last word in mint behind a block cursor. In motion, “it” rolls through Git, grep, SQLite, a shell, Docker, awk, ping and Redis, then returns. Keep the original logo and a clear typography hierarchy. The generated artwork retained in the overview is supplementary; the banner is authored lettering, not a product screenshot.

## Assets and provenance

- [Banner](banner.webp) with its [still](banner.png), and the [phone banner](banner-phone.webp) with its [still](banner-phone.png). The organization page shows the stills to visitors who ask for less motion.
- [Social preview](social-preview.png): the banner's drawing with the logo and name.
- [Brand overview](brand-overview.png) and [outlined SVG](brand-overview.svg).
- [Existing avatar](avatar.png), preserved byte-for-byte from the previous kit.
- [Original generated artwork](source/hero.png), produced with the built-in image generation tool on 2026-11-29; [exact prompt](source/prompt.txt) retained for future art direction.
- Banner source: [page](source/draw.html), [drawing](source/scene.js), [stills](source/stills.mjs) and [motion](source/render.mjs).
- [Tokens](tokens.json) hold the exact palette, copy, principles, and layout direction. [Build source](build.py) composes the overview.
- [Font license](fonts/OFL.txt) is retained.
- [Checksums](checksums.json) cover distributed images, artwork, prompt, drawing source, tokens, and fonts.

Existing organization marks remain the property of their owners. The font license is retained.

## Redraw the banner

The drawing needs Chromium through [playwright-core](https://www.npmjs.com/package/playwright-core), and `img2webp` from libwebp for motion. From `assets/brand/source/`, with `TOOLS` naming a folder where `npm install playwright-core` and `npx playwright-core install chromium` have run:

```sh
node stills.mjs "$TOOLS" out
node render.mjs "$TOOLS" frames out
```

Copy the five images from `out/` to `assets/brand/`, then rebuild the overview and checksums below. A different Chromium or libwebp version may change bytes without changing the picture.

## Rebuild and verify

From the repository root:

```sh
python3 -m venv .venv
.venv/bin/pip install -r assets/brand/requirements.txt
.venv/bin/python assets/brand/build.py
.venv/bin/python assets/brand/build.py --check
python3 scripts/check.py
```

Install `rsvg-convert` from librsvg for exports. Keep the pinned fontTools version and compare the overview with `--check` before publishing. The standard-library validator checks integrity, image sizes and weights, that each pause in the moving banners is a whole frame, and links; it does not replace the render check.

The organization profile references the banners through absolute raw GitHub URLs so they resolve from the organization landing page. Committing a PNG does not set GitHub's repository-level social-preview metadata: upload `social-preview.png` in the repository's Settings → General → Social preview when that separate sharing image is needed. GitHub may cache previously rendered images.
