# Writing the pitch narration

The viewer teaches, trains or runs a school. They did not ask how the product works. They want
to know whether it helps them and whether they can trust it. The narration answers in this
order: the situation they know, what the product does, one example, what stays in their hands,
why the product exists.

## What changes from code-explainer

- No technical term, not even introduced. code-explainer puts the technical name next to the
  plain word because its reader wants to search for it. This viewer does not. Say "Thot cherche
  dans vos documents les passages qui répondent", and leave "recherche hybride" out.
- The "why" is the reason the product exists, not the reason behind a design decision. One
  reason, stated once, near the end.
- No chapter cards, no chapter announcements. The video is one continuous explanation.
- Address the viewer directly: "vous", "vos élèves", "vos cours".
- Trust comes from showing limits. If the source says what the product does not do, keep one
  limit in the video. A pitch with no limit sounds like an advertisement, and teachers stop
  listening.

## Scene pattern

Each scene carries one idea and lasts 10 to 25 seconds.

1. **Situation.** What the viewer already sees at work, then what goes wrong.
2. **The product in one sentence.** Then the two or three things the viewer does.
3. **The example.** A question a learner would ask, the answer, where the answer comes from.
4. **The refusal or the limit.** What the product does when it cannot answer.
5. **Control.** Who validates, where the data lives, who sees what.
6. **Why it exists, then the name.** One sentence of purpose, then the product name and its
   one-line description.

Drop a scene when the source has nothing for it. Do not add one for pricing unless the user asks.

## Sentence rules

- 8 to 18 words per sentence. The viewer hears each sentence once and cannot re-read it.
- One idea per sentence, and say how it links to the previous one (mais, donc, alors, parce que).
  Short sentences with no link sound like a list of slogans.
- Concrete nouns from the viewer's job: cours, élèves, fiche, contrôle, conseil pédagogique.
  Replace "contenus" and "ressources" with the thing itself.
- Active voice with the actor named: "Vous relisez", "Thot cite", "L'élève clique".
- No rhetorical question, no "imaginez", no "et si", no superlative, no "révolutionner".
- Numbers only when the source gives them and they help the viewer. Write them as words.
- Product and brand names: check the pronunciation in the draft audio. Respell a name the voice
  reads wrong, in the narration only ("Tote" for a voice that reads "Thot" as "to").

## Sync constraints (same engine as code-explainer)

- Sentences split on `. : ? !` followed by a space. Each sentence start is a sync point.
- Start the sentences a scene syncs on with distinct words. `at("…")` matches the first sentence
  that contains the fragment.
- Do not put a colon inside a sentence you want to keep whole.

## Check against the source

After writing, list each factual claim of the narration next to the passage of the source that
supports it. Remove or correct any claim with no passage. Report the removals to the user.
