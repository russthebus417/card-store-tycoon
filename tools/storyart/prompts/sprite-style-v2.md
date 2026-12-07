# Sprite style spec v2 (from Russ via Claude, Dec 7 2026): applies to ALL story sprites

Put this block in every sprite generation prompt (after the creature description), together with `ref/mosskip6x.png`:

Clean 16-bit pixel art sprite, as if drawn at about 144x126 pixels and scaled up: big crisp square pixels. Solid dark outline 1-2 pixels thick around the whole creature, drawn in darker shades of the creature's own colours (not pure black). Smooth cel shading: each colour uses only 3-4 flat tones (shadow, base, light, highlight) in clean simple shapes, light from the top-left. No noise, no speckles, no dithering, no stray single pixels, no grainy texture: every colour area solid and tidy. Bright saturated colours with clear contrast between body parts. Clear simple silhouette, full body visible, three-quarter view facing RIGHT, big expressive eyes, confident pose. Only this one creature. Flat solid magenta #FF00FF background, no shadow, no ground, no glow, no scenery, no text.

Notes:
- If an edit-style prompt uses the old sprite as a reference, the generator copies that render almost exactly. To get a cleaner render, use only the Mosskip ref plus a full text description (as done for Oakengale, Scythyst and Razorfan in the palette pass).
- Post-process: `python3 tools/storyart/pixelize.py sprite IN OUT --colors 40 --bright B` (style 2 is now the default):
  - It removes background-tinted pixels anywhere inside the art, including enclosed gaps. Bright magenta and pure green are detected; violet and purple bodies are kept.
  - It removes stray single pixels, but keeps dark line-work, eye shine and soft shading steps.
  - Thin near-black line-work is re-tinted to a dark shade of the neighbouring colour. Big intentional black areas (obsidian masks, pupils) stay.
  - The 1-art-px outer outline is now a dark shade of the local body colour, not one brown-black. The 1-px dark magenta fringe stays, as Mosskip has one.
  - `--style 1` gives the old behaviour.
