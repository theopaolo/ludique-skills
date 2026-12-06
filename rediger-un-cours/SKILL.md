---
name: rediger-un-cours
description: Écrire, réécrire ou relire un cours de développement en français pour Carnet (carnet.ludique.dev) ou un support du même type. À utiliser dès qu'on crée un cours ou un chapitre, qu'on transforme des notes ou une fiche en cours, qu'on ajoute un exercice, un atelier ou une séance, ou qu'on demande d'auditer, d'alléger ou de corriger un cours existant. Les règles viennent des réécritures de l'auteur sur des cours générés par IA. Charge redaction-francaise pour le style des phrases.
metadata:
  version: "1.0.0"
---

# Rédiger un cours

Un cours de Carnet doit se lire seul, des semaines après la séance, par un apprenant développeur qui n'a pas le formateur à côté de lui. Les cours générés par IA échouent toujours aux mêmes endroits. Ils empilent des précautions sur des cas absents de l'exercice, gardent la logistique de séance et commentent leurs propres choix. Leurs exemples sont pris hors du fil rouge. `references/corrections.md` décrit ces défauts avec des exemples tirés des réécritures de l'auteur. Lis-le avant d'écrire.

Charge aussi la skill `redaction-francaise` : elle règle le style des phrases (liens logiques, verbes, jargon, calques de l'anglais). Cette skill-ci règle le reste, c'est-à-dire la pédagogie, le processus et les conventions de Carnet. Dans un cours, les guillemets sont droits ("...") et un terme passe en italique.

## Le processus

Six étapes. L'auteur valide les deux premières avant que la rédaction commence, parce qu'un mauvais fil rouge oblige à tout réécrire.

### 1. Le brief

Écris un brief court et fais-le valider. Il fixe :

- le public et ses prérequis, en phrases concrètes ("sait écrire des fonctions et manipuler des tableaux en JavaScript")
- les objectifs : ce que l'apprenant saura faire, avec des verbes d'action
- le mode : autonomie ou présentiel. Le mode décide du vocabulaire ("Exercice" ou "Atelier") et de la fin des exercices ("Vérifier votre travail" ou "Rendu :")
- la forme d'adresse, "tu" ou "vous", tenue dans tout le cours
- le fil rouge : un seul programme ou projet que les chapitres font évoluer, avec ses données (noms, chiffres, fichiers)
- les sources primaires : documentation officielle, texte d'origine d'une définition, référentiel (RGAA, RNCP)
- le langage et l'environnement d'exécution des exemples (Node 24, SQLite...)

Si une partie manque et ne se déduit pas des cours voisins, demande-la.

### 2. Le plan

Une ligne par chapitre : le titre (une action ou un contenu, sans question), ce que l'apprenant y fait sur le fil rouge, la notion introduite. Sépare le parcours essentiel des approfondissements. Chaque chapitre de cours doit se lire seul : un projet qui se construit d'un chapitre à l'autre devient un atelier séparé (`atelier: true`), avec ses propres chapitres. Vérifie qu'aucun chapitre ne double un autre cours de Carnet. Si le contenu existe ailleurs, inclus-le (`<!-- include ... -->`) ou mets un lien.

### 3. La rédaction

Chapitre par chapitre, avec `references/conventions-carnet.md` pour le format. Chaque notion part d'un problème concret du fil rouge, montre la solution directe, dit pourquoi elle coince, puis introduit la notion. Le code est complet, exécutable et vérifié par des assertions. Chaque consigne donne le fichier, l'endroit et le résultat attendu.

Quand plusieurs agents rédigent en parallèle, chacun écrit ses brouillons dans le scratchpad de la session. Un seul auteur intègre les fichiers dans `src/cours/`. Les brouillons, notes et rapports de travail ne vont pas dans le dépôt.

### 4. La vérification exécutable

Chaque bloc de code publié doit tourner. `scripts/blocs.py` inventorie les blocs d'un cours, les affiche avec leur `fichier:ligne` ou les écrit dans des fichiers séparés :

```sh
python3 -I <dossier de la skill>/scripts/blocs.py src/cours/<cours>
python3 -I <dossier de la skill>/scripts/blocs.py src/cours/<cours> --lang ts --out <scratchpad>/blocs
```

Exécute ensuite chaque bloc et compare sa sortie à celle que le texte annonce. Une erreur volontaire montrée dans le cours doit échouer avec le message cité. Quand un cours a beaucoup de code, la vérification devient un contrôle permanent du dépôt : `scripts/check-<cours>.mjs`, ajouté à `npm run check`. `scripts/check-sql-orm.mjs` dans Carnet sert de modèle, puisqu'il exécute les 59 blocs SQL du cours sur le schéma de l'Atelier.

Vérifie aussi chaque lien externe en l'ouvrant, et chaque attribution (auteur, date) dans la source primaire.

### 5. La relecture indépendante

Lance un sous-agent qui n'a pas participé à la rédaction. Donne-lui le brief, la liste des fichiers, `references/relecture.md` et `references/corrections.md`, sans tes notes de rédaction. Il rend un rapport fichier:ligne, sans modifier les fichiers. Applique les corrections et garde les "précisions à conserver" qu'il liste. Un relecteur qui a écrit le texte le valide presque toujours, d'où cette séparation.

Pour auditer un cours existant, commence directement par cette étape.

### 6. L'intégration

- `updatedAt` à la date du jour sur chaque page modifiée
- `npm run check` dans le dépôt Carnet
- le rendu dans Helium, en largeur mobile (390 px) et en version imprimable si le cours en a une
- le passage de `scan.py` de `redaction-francaise` sur les pages construites

Rends un compte rendu court : ce qui a été écrit, ce qui a été vérifié et comment, et ce qui n'a pas pu l'être.

## Règles à garder en tête pendant la rédaction

Les détails et les exemples sont dans `references/corrections.md`. Ces règles reviennent le plus souvent :

1. Ne mentionne une limite de l'exemple que si l'apprenant peut l'observer en le lançant.
2. Pas de durée, de jour, de formateur, de binôme ni de renvoi aux slides.
3. Pas de phrase qui annonce le chapitre, présente un tableau ou répète qu'une solution simple suffit.
4. Une source se présente par ce qu'elle apporte, dans la phrase, sans lecture guidée ni critique.
5. Un seul fil rouge, et chaque notion part d'un problème qu'il pose. Chaque chapitre repart d'un état connu, et les projets suivis vont dans un atelier.
6. Une consigne donne le code complet, l'endroit et le résultat attendu.
7. Le code n'enseigne que la notion : pas de durcissement ni de validation annexe.
8. Un fait vérifiable plutôt qu'une croyance ou une métaphore. Un chiffre a une source et une date.
9. Le terme que l'apprenant verra dans l'outil, glosé à sa première apparition.
10. Pas d'image générée ni de diagramme qui répète le texte.

## Fichiers de la skill

- `references/corrections.md` : les 17 corrections relevées dans l'historique de Carnet, avec leur fréquence et des exemples avant/après.
- `references/conventions-carnet.md` : fichiers, frontmatter, forme des pages, exercices, code, composants HTML, diagrammes.
- `references/relecture.md` : la grille et le format de rapport du relecteur.
- `scripts/blocs.py` : inventaire et extraction des blocs de code d'un cours.
