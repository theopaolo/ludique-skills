# The pitch video (Manim)

`narrated.py`, `tts.py` and `assemble.py` are the code-explainer scripts, unchanged. The
difference is in what the scenes draw. Worked example: `references/example/` (Thot pitch for
teachers, French, 6 scenes).

## Look

- Light background: the product's page surface, with its ink and one accent. The dark
  3Blue1Brown look says "mathematics lecture" to this audience. Pass the tokens to
  `setup_project(theme=…)`.
- The product's own font, converted with `woff2_to_otf.py`.
- Draw things the viewer recognises: a sheet of paper for a course document, a speech bubble
  for a question, a card for an answer, a tick for a validation. No graph, no axis, no box
  labelled with a system component.
- Text on screen is short and large: 28 pt minimum for anything the viewer must read, 22 pt for
  a source reference. Put the example exchange on screen in full, because the viewer reads it.
- One picture per scene, built step by step as the voice speaks. Keep it on screen until the
  scene ends, then `wipe()`.
- No `tech()` tags and no chapter `card`. `cap()` is available for one short key phrase per
  scene, when the picture alone does not say it.
- The last scene shows the product name and its one-line description, and holds 2 seconds.

## Scene structure

- One scene per narration key. `self.at("fragment")` before the animation of that sentence,
  `self.finish()` at the end.
- Run times 0.4 to 1.2 s. A long animation makes the next `at()` late.
- Build helpers once at the top of `scenes.py` (sheet, bubble, answer card, tick) and reuse them
  in every scene, so the document drawn in scene 2 is the same object the answer cites in scene 3.

## Layout

- Frame is ±7.1 × ±4 units. Keep 0.6 of margin.
- `Text` has no auto-wrap: insert `\n` every 40 characters or so at 28 pt.
- No LaTeX. Unicode in `Text` works, but check that the product font has the glyph
  (web subsets often lack arrows: draw an `Arrow` instead of typing →).
- Never call `.animate` on a mobject that is not in the scene.
- Review before the final render: `--quality low`, then one frame sheet per scene
  (`ffmpeg -i S03.mp4 -vf "fps=6/<dur>,scale=480:-1,tile=6x1" -frames:v 1 sheet.png`) and read it.

## Voice

- Draft: `tts_say.py` (macOS `say`, voice Thomas for French). It gives exact sentence starts.
- Final: `tts.py` with a native voice of the viewer's language. Warm and calm suits this
  audience better than a trailer voice: stability 0.5, style 0.1.
- A 2-minute video is about 1 800 characters, so about 1 800 ElevenLabs credits.

## Rendering

Pass `--jobs 1` to `assemble.py`. Scenes that share the same text (the same question bubble or
document title in two scenes) write the same Pango SVG cache file, and parallel jobs fail with
`ParseError: no element found`. Six short scenes render in under a minute in sequence.

## Encoding

`assemble.py` at final quality gives 1080p30 H.264 with mono AAC 64 k. A 2-minute pitch on a
flat background lands near 2 to 4 MB.
