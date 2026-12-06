# Grille de relecture d'un cours

Cette grille sert à l'agent relecteur. Il lit le cours sans avoir participé à sa rédaction, avec seulement le brief, cette grille et `corrections.md`. Il ne modifie aucun fichier : il produit un rapport, et l'auteur décide.

Le format reprend l'audit du cours POO d'octobre 2026, qui a guidé la réécriture `abbfda3`.

## Le critère

Une précision mérite sa place si elle aide l'apprenant à lire l'exemple, à réussir l'exercice ou à comprendre la notion étudiée. Une information exacte peut être superflue à cet endroit.

Pour chaque phrase douteuse, pose la question : un apprenant seul, chez lui, perdrait-il quelque chose si elle disparaissait ?

## Ce qu'il faut chercher

Dans cet ordre, parce que les premiers défauts sont les plus fréquents :

1. Les précautions sur des cas que l'exercice ne pose pas (réseau, concurrence, formulaire, production).
2. La logistique de séance : durée, jour, animateur, binôme, "à rendre", renvoi aux slides.
3. Le méta-discours : annonce du chapitre, présentation d'un tableau, rappel répété qu'une solution simple suffit, critères d'évaluation.
4. Les sources mal présentées : lecture guidée, lien nu, critique de la source, biographie, attribution non vérifiée.
5. Une notion introduite sans problème concret du fil rouge, ou un exemple pris hors du fil rouge.
6. Une consigne vague ("en vous inspirant de") ou sans résultat attendu.
7. Du code qui n'enseigne pas la notion (durcissement, validations annexes).
8. Une croyance présentée comme un fait, un chiffre sans source ni date.
9. Une forme d'adresse qui change dans le cours, des guillemets « » dans la prose.
10. Une image décorative, un diagramme qui répète le texte.
11. Un exercice qui déborde de la théorie. Pour chaque exercice ou exemple pratique, réponds à deux questions. Quelle notion des objectifs de `index.md` fait-il pratiquer ? Peut-on le faire sans avoir fait les exercices des chapitres précédents ? Une partie qui enseigne une notion absente des objectifs, ou un projet qui se poursuit sur plusieurs chapitres, va dans un atelier séparé (voir `conventions-carnet.md`).

Signale aussi ce que `redaction-francaise` couvre : phrases sans lien, jargon non défini, calques de l'anglais.

## Ce qu'il faut garder

Un relecteur zélé coupe trop. Ne propose pas de retirer :

- une limite qui explique un comportement observable de l'exemple ("Les données disparaissent à chaque exécution")
- les règles métier, les valeurs attendues et l'ordre des opérations qui servent de critère de réussite
- les consignes de démarrage (copie de départ, commande, version de Node)
- l'explication minimale d'une syntaxe utilisée dans un extrait (`Promise`, `unknown`, `Omit`)
- une distinction qui évite une confusion créée par la notion elle-même (`#` en UML et en JavaScript)

## Format du rapport

```markdown
# Relecture de <cours>

<Date, fichiers lus, version lue.>

## Diagnostic

<Deux ou trois paragraphes : le défaut dominant et ce qu'il faut préserver.>

## Coupes et corrections

| Fichier et ligne | Passage | Recommandation |
| --- | --- | --- |
| `02-strategy.md:75` | "`annuler` n'a aucun rôle dans ce calcul." | Supprimer. L'exemple n'appelle pas `annuler`. |

## Précisions à conserver

- <Passage> : <pourquoi il sert l'apprenant.>

## Ordre conseillé

1. <Le défaut le plus fréquent d'abord.>
```

Cite le passage mot pour mot, avec le numéro de ligne de la version lue. Une recommandation dit quoi faire de la phrase : supprimer, déplacer (où), réécrire (comment).
