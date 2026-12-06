---
name: pitch-explainer
description: Turn a product presentation, brief or pitch document into a short narrated explainer video (60 to 150 seconds, Manim animation, ElevenLabs voice) for a non-technical audience such as teachers, school heads, trainers, partners or funders. The video says what the product is and why it exists, with one worked example from the viewer's own job and no technical vocabulary. Use this whenever the user asks for a pitch video, a short or simple explainer video, a "vidéo de présentation", or a video for teachers, a school direction, clients or any audience that does not read code, even when they point at the code-explainer skill and ask for a simpler version. For a technical audience that wants the mechanism and the design decisions, use code-explainer.
---

# Pitch explainer: one short video for people who do not read code

This skill is the non-technical sibling of `code-explainer`. It keeps the same production chain
(narration JSON, voice with timestamps, one Manim scene per narration segment, `assemble.py`) and
changes what the video says and how it looks.

| | code-explainer | pitch-explainer |
|---|---|---|
| Viewer | developer, often the author | teacher, school head, trainer, funder |
| Source of truth | the current code | the presentation or brief the user gives |
| Question answered | how it works and why it is built this way | what it is, what it changes for me, why it exists |
| Length | 8 to 12 min | 60 to 150 s |
| Vocabulary | plain word plus the technical term | plain words only |
| Deliverable | site with demos, plus video | the video on a one-screen page |

## Inputs to settle first (ask only what you cannot infer)

- **Source document**: the presentation, brief or product page. Every claim in the video comes
  from it. Read it whole before writing.
- **Viewer**: one role, named ("enseignant de lycée", "directrice de CFA"). A teacher wants to
  know what happens in class and how much work it costs. A school head wants to know who
  controls the content, where the data lives and what it costs. If the user names two roles,
  write for the first and give the second one scene.
- **Language**: the viewer's. French by default.
- **Design system**: the product's tokens and font (DESIGN.md, tokens.css). The video uses the
  product's light surface, ink and accent, so it looks like the product and like the
  presentation it comes from.
- **Voice**: an ElevenLabs key in `ELEVENLABS_API_KEY`, on the command line only, never in a
  file. Without a key, build the draft with `tts_say.py` and say so in the report.

## Workflow

Work in the session scratchpad (`work/` below). `scripts/` and `references/` are this skill's
folders, next to this SKILL.md. Call the scripts by absolute path.

### 1. Find the pitch in the source

Write these five lines before any narration. If one is missing from the source, ask the user.

1. The situation the viewer already lives ("your students already ask ChatGPT").
2. What goes wrong in it, in one sentence the viewer would say themselves.
3. What the product does, in one sentence without a technical word.
4. One example exchange from the viewer's subject, copied or adapted from the source.
5. What stays under the viewer's control (review, publication, data, price).

### 2. Write the narration (read `references/writing.md`)

`work/video/narration.json`, one key per scene. Five to seven scenes, 900 to 2 200 characters
in total (about 15 characters per second). Check every sentence against the source and remove
any feature the source does not state.

### 3. Voice

Draft first, final voice once the text and the pictures are approved. The draft costs nothing.

```bash
python scripts/tts_say.py work/video/narration.json --voice Thomas --out work/video/audio
ELEVENLABS_API_KEY=… python scripts/tts.py --list-voices --lang fr
ELEVENLABS_API_KEY=… python scripts/tts.py work/video/narration.json --voice <id> --out work/video/audio --force
```

Sentence timings differ between the two voices. Re-render and re-check `LATE` after the swap.

### 4. Scenes (read `references/video.md`)

```bash
bash scripts/setup_env.sh work
work/.venv/bin/python scripts/woff2_to_otf.py work/video/fonts <product font .woff2 files>
cp scripts/narrated.py work/video/
```

Write `work/video/scenes.py`, one `Narrated` subclass per narration key. Preview, read the frame
sheets, fix, then render final:

```bash
cd work/video
../.venv/bin/python scripts/assemble.py scenes.py --scenes S01 … --quality low --out preview.mp4 --manim ../.venv/bin/manim
../.venv/bin/python scripts/assemble.py scenes.py --scenes S01 … --out ../site/pitch.mp4 --poster-at 20 --manim ../.venv/bin/manim
```

### 5. Publish

Copy `assets/page.html` to `work/site/index.html`, set the title, the one-line summary and the
tokens, then publish it with the Artifact tool (`files`: `pitch.mp4`, `poster.jpg`). Report the
link, the length, the voice used (say when it is the draft voice) and any claim you removed
because the source did not support it.

## Quality bar

- A viewer who has never heard of the product can say what it does after the first 30 seconds.
- No technical word in the narration or on screen: no model, corpus, RAG, embedding, index,
  API, pipeline, open source without its plain meaning ("le code est public").
- One worked example, from the viewer's subject, shown as the product shows it.
- Every claim is in the source document. Features the source lists as limits or as future work
  are not shown as present.
- The video ends on the product name and its one-line description, not on a call to action the
  user did not ask for.
- Frame sheets show no overlapping text, no text under 22 pt, no `LATE` over 1 s.
- Length within 60 to 150 s, file under 15 MB.
