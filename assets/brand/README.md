# You Build It brand kit

![You Build It nine-panel brand system](brand-overview.png)

## Idea and repository evidence

**The engineering workbench.** The public platform teaches engineering through real applications. Its examples span command-line tools, web development, and systems. Exploded modules, registration marks, and a construction grid express learning how a tool fits together. Forest green and ivory connect to the platform palette; chartreuse highlights the act of assembly. The headline follows the public platform's existing “Less watching. More building.” direction.

Reviewed on 2026-11-29: [Platform](https://github.com/youbuildit/youbuildit.dev), [examples](https://github.com/youbuildit/youbuildit-examples), and [feedback](https://github.com/youbuildit/youbuildit-feedback).

## Identity

Keep the existing organization avatar unchanged, including its proportions and colors. The avatar is the identity mark; the illustration is a supporting visual, not a replacement logo. Leave at least one quarter of the avatar width as clear space. The profile uses a 40 px avatar; use 48 px or larger for standalone applications when possible. Do not redraw the logo from the generated illustration.

**Promise:** Less watching. More building.

**Core idea:** Understand it by making it.

**Audience:** For engineers who learn by making things.

## Color

| Role | Hex |
| :--- | :--- |
| background | `#12372C` |
| foreground | `#F3F1DF` |
| muted | `#C0D1BE` |
| rule | `#234A3C` |
| primary | `#C8E776` |
| surface | `#1B4435` |

Use foreground for main copy, muted for supporting copy, and primary for small highlights. Rules and surfaces separate areas; they are not text colors. The unchanged avatar and illustration may contain additional legacy or material colors. The palette is a layout system, not a requirement to recolor the logo.

## Typography and layout

Geist is the primary face. Use weight 550–600 for headings, 400–500 for supporting copy, and short uppercase labels for navigation or detail. Font source and its SIL Open Font License are retained in [fonts/](fonts/). Exports outline all lettering, so viewers need no installed fonts.

The preview is 1200 × 630, with a minimum 32 px copy safety margin. The overview is 1600 × 1120 with a 3 × 3 grid. Keep the organization name readable at thumbnail sizes and repeat the core palette across all applications. Use the SVG for resizing and the PNG for GitHub and sharing.

## Voice

Speak directly to the builder. Focus on understanding working software, choosing an approach, and owning the code. Avoid invented completion metrics or unsupported course and pricing claims.

## Visual direction

Use the engineering workbench imagery. Keep one central idea, generous space, and fine detail that supports the subject. Avoid a shared template across the three organizations, pixel-art islands, generic AI gradients, stock dashboards, and unreadable fake interface text. Artwork is an original generated brand illustration; it is not a screenshot, architecture specification, or a measured product behavior.

## Assets and provenance

- [Social preview](social-preview.png) and [outlined SVG](social-preview.svg).
- [Brand overview](brand-overview.png) and [outlined SVG](brand-overview.svg).
- [Existing avatar](avatar.png), preserved byte-for-byte from the previous kit.
- [Original generated artwork](source/hero.png), produced with the built-in image generation tool on 2026-11-29; [exact prompt](source/prompt.txt) retained for future art direction.
- [Tokens](tokens.json) hold the exact palette, copy, principles, and layout direction. [Build source](build.py) defines compositions.
- [Font license](fonts/OFL.txt) and [third-party technology icon notice](icons/LICENSE.md) are retained. Technology SVGs are supporting assets rather than the main preview composition.
- [Checksums](checksums.json) cover distributed images, artwork, prompt, tokens, fonts, and supporting icons.

Existing organization marks remain the property of their owners. Font and third-party icon licenses are retained; this kit does not grant rights to third-party marks.

## Rebuild and verify

From the repository root:

```sh
python3 -m venv .venv
.venv/bin/pip install -r assets/brand/requirements.txt
.venv/bin/python assets/brand/build.py
.venv/bin/python assets/brand/build.py --check
python3 scripts/check.py
```

Install `rsvg-convert` from librsvg for exports. Rendering uses the retained font and local sources; generation is not needed to rebuild. Keep the pinned fontTools version and compare exports with `--check` before publishing. The standard-library validator checks integrity and links; it does not replace the render check.

The organization profile references the PNG through an absolute raw GitHub URL so it resolves from the organization landing page. Committing a PNG does not set GitHub's repository-level social-preview metadata: upload `social-preview.png` in the repository's Settings → General → Social preview when that separate sharing image is needed. GitHub may cache previously rendered images.
