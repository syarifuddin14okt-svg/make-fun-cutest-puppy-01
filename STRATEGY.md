# Strategy — Draw the Cutest Puppy

## Approach
The puppy is drawn entirely with code in `draw.py` (Python + Pillow), with no
stock art or tracing. `main.ts` simply copies the committed `entry.png` to the
output directory, so the graded run is deterministic and needs no network.

## Rendering technique
- **Supersampling:** the scene is rendered at 2048×2048 (2×) and downscaled to
  1024×1024 with Lanczos resampling. Every shape helper (`ell`, `circ`,
  `poly`, `line`, `arc`, `rrect`) scales its coordinates by the same factor,
  which softens the hard edges PIL primitives would otherwise leave.
- **Soft shading:** the sun glow, head shading, and blush use translucent
  RGBA layers with Gaussian blur, composited over the base image, instead of
  flat fills — this keeps the picture warm rather than clip-arty.
- **Layered shapes:** ears, tail, and chest fluff are built from many
  overlapping circles along a curve, giving tapered, organic silhouettes that
  a single ellipse cannot.

## Composition and cuteness choices
- **Proportions first:** the head is deliberately oversized relative to the
  sitting body, with huge glossy eyes (dark iris, two white highlights, a
  lash arc), a small heart-ish nose, tongue out, and pink blush — the classic
  neoteny cues that read as "cute" at thumbnail size.
- **Asymmetry for character:** a golden patch over one eye, a wagging tail
  curling up on the right, a head tuft, freckles, and a heart-tag collar keep
  the puppy from looking like a symmetric template.
- **Setting:** a peach-to-mint sunrise gradient, soft clouds, layered hills,
  and a flower meadow frame the puppy without competing with it; a butterfly
  by the right ear and a few floating hearts/sparkles add story. Foreground
  flowers are kept to the bottom corners so the paws stay readable.
- **Palette:** warm cream/gold fur against green meadow and pastel sky, with
  brown floppy ears for contrast around the face.

## Revisions made
- First pass had flat fills and visibly jagged ellipse edges; switching to
  2× supersampling plus blurred translucent shading fixed both.
- The initial ears were single ellipses that looked like paddles; rebuilding
  them as layered teardrops of shrinking circles made them read as floppy.
- Eyes were enlarged and given a second smaller highlight after the first
  render looked dull; blush was softened into three fading layers so it
  glows instead of stamping two pink discs.
- Flowers/grass use a fixed random seed (7) and are excluded from the area
  behind the puppy's body, so regeneration is reproducible and the subject
  stays uncluttered.
