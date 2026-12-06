# ludique-skills

Skills pour agents de code (Claude Code, Codex et les autres agents qui lisent `SKILL.md`).

| Skill | Rôle |
| --- | --- |
| `redaction-francaise` | Écrire et relire des textes français clairs, sans style télégraphique ni calques de l'anglais |
| `rediger-un-cours` | Écrire ou relire un cours de développement en français, s'appuie sur `redaction-francaise` |
| `adr` | Enregistrer les décisions d'architecture sous forme d'ADR |
| `code-explainer` | Expliquer une fonctionnalité de code par un site interactif et une vidéo narrée |
| `pitch-explainer` | Tirer d'un pitch produit une vidéo narrée de 60 à 150 secondes pour un public non technique |

`code-explainer` et `pitch-explainer` demandent une clé ElevenLabs dans `ELEVENLABS_API_KEY` pour la voix.

## Installer

```sh
npx skills add theopaolo/ludique-skills --skill redaction-francaise
```

Ou copier le dossier d'une skill dans `~/.claude/skills/` ou `~/.agents/skills/`.

## Licence

MIT, voir `LICENSE`.
