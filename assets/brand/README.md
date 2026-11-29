# You Build It profile assets

The banner is an original SVG layout, with the existing logo preserved
as an embedded raster image. Lettering is outlined so exports do not depend on
installed fonts. The right-hand pixel-art scene is generated artwork, kept as a source PNG and
embedded unchanged in the composition. It is not an interface screenshot.

## Sources

- Logo: unchanged public organization avatar, retrieved 2026-11-29 from
  https://avatars.githubusercontent.com/u/189405296?v=4.
- Palette: the existing logo and product colors, with supporting light/dark
  neutrals recorded in [tokens.json](tokens.json).
- Geist: the font used by You Build It's public platform, retained from
  `youbuildit/youbuildit.dev` at `public/fonts/GeistVF.woff`. Adopted here for the
  profile typography; its [SIL Open Font License](fonts/OFL.txt) is retained from
  the official `vercel/geist-font` repository's `OFL.txt`.
- Technology marks: Simple Icons at revision `2890d4bd37a8a7262442a0d558325cd040217522`;
  original SVGs and its CC0 notice are retained in [icons/](icons/). Brand names
  and marks remain the property of their respective owners; no endorsement is implied.
- Illustration: generated for this profile on 2026-11-29, using the Transmute Games
  banner as a style reference for isometric pixel art, with a distinct subject
  and this organization’s palette. Original source: [source/hero.png](source/hero.png).
- Layout and exact copy: [build.py](build.py) and [tokens.json](tokens.json).

Keep the original logo proportions and the text's 58 px left margin. The
illustration may extend into the right gutter. Use
[the PNG](social-preview.png) for sharing and [the SVG](social-preview.svg) for
scalable use. No license is granted for third-party organization marks by this kit.
