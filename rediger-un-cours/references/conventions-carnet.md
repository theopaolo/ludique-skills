# Conventions de Carnet

Carnet est le site Astro qui publie les cours (`carnet-de-dev`, https://carnet.ludique.dev). Ces conventions décrivent ce que les cours publiés font réellement. Lis aussi `PRODUCT.md` à la racine du dépôt.

## Fichiers

- Un cours vit dans `src/cours/<cours>/`. `index.md` est sa page d'accueil, les autres `.md` sont les chapitres.
- Un fichier qui commence par `_` n'est pas une page. Une autre page l'inclut avec une ligne seule : `<!-- include stories-backlog/_user-stories.md -->`.
- `src/cours/documentation/` est généré par `node scripts/import-documentation.mjs`. Ne le modifie pas à la main.
- Les fichiers téléchargeables (programme de départ, corrigé, schéma SQL, fiches) vont dans `public/ressources/<cours>/` et se lient en `/ressources/<cours>/<fichier>`.
- Un cours privé est listé dans `src/lib/private-courses.mjs`.

## Frontmatter

```yaml
---
title: 'Ajouter un tarif avec Strategy'
order: 5
publishedAt: "2026-10-15"
updatedAt: "2026-10-23"
---
```

- `order` fixe l'ordre des chapitres. Il accepte un décimal (`2.5`) pour insérer une page.
- `updatedAt` change à chaque retouche du contenu. `npm run check` contrôle les dates.
- `hidden: true` garde une page de travail hors du build (grille remplie, guide d'animation).
- Le `# Titre` de la page reprend `title` mot pour mot.

## Page d'accueil d'un cours

Un cours en autonomie suit cet ordre :

1. un paragraphe qui dit ce que l'apprenant va construire, sur le fil rouge
2. `## Prérequis`
3. `## Objectifs`, sous la forme "Ce cours vous aide à :" puis une liste
4. `## Chapitres` ou un parcours numéroté, avec une ligne par chapitre : `[Titre](/cours/chapitre/) : ce qu'on y fait`
5. `## Pour pratiquer`

Quand le cours est long, il distingue un parcours essentiel des approfondissements ("peuvent attendre la fin du parcours").

Un cours de présentiel (ux-ui) ajoute `## Le projet`, une liste de liens de travail et un tableau `Atelier | Ce que vous faites | Rendu`. Un cours lié au titre professionnel se termine par le lien vers le référentiel (DWWM RNCP37674).

## Chapitre

- Un premier paragraphe situe le chapitre sur le fil rouge.
- Les `##` nomment une action ou un contenu ("Rendre les pages lisibles sur mobile").
- Une notion suit la structure de `redaction-francaise` : définition d'origine, "En clair", "Le repérer", exemple avant/après, nuance.
- La fin du chapitre a au plus deux sections : `## Sources` pour ce qui appuie le texte, `## Pour aller plus loin` pour les lectures facultatives. Les anciens titres "À lire" et "Ressources" sont à remplacer quand on retouche une page.

### Séance de pattern ou de refactoring (modèle POO)

`# Ajouter un tarif avec Strategy` puis :

1. deux paragraphes : la demande avec un chiffre, puis "Travaillez dans une copie de `ateliers.ts`"
2. `## Le problème` : la solution directe en quelques lignes, puis pourquoi elle coince
3. `## La refacto pas à pas`, avec `### Étape 1, le contrat`, `### Étape 2, les classes qui le respectent`...
4. `## À vous` : une consigne et la valeur attendue
5. `## La même idée avec une fonction`
6. `## Pour réviser` : la fiche, la référence externe, la séance liée

## Cours et ateliers séparés

Un cours explique des notions. Un atelier est un projet guidé qui les met en pratique sur plusieurs étapes. Les deux vivent dans des dossiers séparés de `src/cours/`, et l'accueil les liste dans deux sections.

- Un atelier porte `atelier: true` dans le frontmatter de son `index.md`. Il peut avoir des chapitres (`mini-framework/`) ou tenir en une page (`atelier-ssg/`).
- L'`index.md` de l'atelier commence par ce qu'on construit, puis liste les chapitres de cours à lire avant, avec leurs liens.
- Le cours renvoie à l'atelier depuis son `index.md` et depuis le chapitre dont l'atelier est le prolongement.
- Un exemple court qui illustre une notion reste dans le chapitre, à condition de partir d'un état connu (une copie du programme de départ, un schéma fourni). Ce qui dépend de l'exercice du chapitre précédent part dans l'atelier.
- Quand une page change d'adresse, ajoute une redirection dans `redirects` de `astro.config.mjs`.

## Exercices

- "Exercice" dans un cours en autonomie, "Atelier" dans un cours de présentiel. Le titre suit la forme `## Atelier : dessiner le parcours du persona`.
- La consigne fixe le résultat attendu et l'outil pour le vérifier. Les étapes numérotées décrivent un geste et ce qu'on doit observer.
- Un cours en autonomie termine l'exercice par `## Vérifier votre travail`. Un atelier de présentiel termine par une ligne `Rendu : ...` qui dit quoi produire et où le ranger.
- Un auto-contrôle s'appelle `## Vérifier votre compréhension` (ou `### À vous de reconnaître`) : 3 à 4 questions sur les erreurs typiques, réponses dans un `<details>`.
- Un corrigé va dans `<details class="course-details"><summary>Comparer avec une correction expliquée</summary>`, avec le programme complet et deux paragraphes d'explication.
- Les garde-fous sont explicites : "Ne créez pas de compte et ne payez rien", "Utilisez des coordonnées fictives".

## Code

- Les exemples s'exécutent. En TypeScript : `node fichier.ts` sous Node 24, `import assert from "node:assert/strict"` en tête, des assertions plutôt que des `console.log` de démonstration.
- Indentation en tabulations, noms en français (`reserver`, `TarifSolidaire`), champs privés en `#`, montants en centimes entiers.
- Un cours de POO écrit ses exemples en classes (`interface`, `implements`, `new`). La version en fonctions vient dans une section à part.
- La modification d'une classe existante passe par un bloc `diff` avec un commentaire `// Les champs, le constructeur et les autres méthodes ne changent pas.`
- Un corrigé complet est téléchargeable dans `public/ressources/<cours>/`.
- Le langage du bloc est toujours indiqué (`ts`, `sql`, `bash`, `text`). Utilise `ts`, pas `typescript`.

## Composants HTML dans le Markdown

Laisse une ligne vide après la balise ouvrante et avant la balise fermante, sinon le Markdown à l'intérieur n'est pas rendu.

```html
<aside class="course-note">

La règle clé du passage, en une ou deux phrases.

</aside>

<details class="course-details">
<summary>Comparer avec une correction expliquée</summary>

Un aparté, un corrigé ou une réponse.

</details>

<figure class="course-figure">
  <img src="..." alt="Description complète de ce que montre l'image" width="800" height="450" loading="lazy">
  <figcaption>Légende. Source : <a href="...">auteur</a>.</figcaption>
</figure>
```

`course-intro` sert à l'introduction d'une page d'accueil (image et objectif). `course-media` sert aux vidéos.

## Diagrammes

- Mermaid, toujours avec `accTitle` et `accDescr` en phrases complètes.
- `sequenceDiagram` pour l'ordre des appels, `classDiagram` pour l'héritage et la composition, `flowchart` pour un trajet.
- ` ```mermaid play ` rejoue un flowchart flèche par flèche. Utilise-le seulement quand l'ordre des flèches compte.
- ` ```animated ` est un diagramme de séquence pas à pas, avec une barre de contexte (`%% budget:`, `%% ctx:`, `%% note:`). Le site affiche une version texte en dessous.
- Un diagramme montre une notion. Ne l'ajoute pas pour décorer, et retire celui qui répète le texte.

## Fiche aide-mémoire

Une page HTML autonome dans `public/ressources/<cours>/fiches/`, dans un autre domaine que le cours pour tester le transfert. Elle contient une définition en une phrase, la citation d'origine datée, un schéma, les rôles en `<dl>`, "Le reconnaître", un exemple web réel, puis "À vous" avec une question et sa réponse. Elle se termine par un lien vers la séance.

## Lexique

Une entrée par terme, avec ses formes française et anglaise ("CTR, taux de clic"). Une phrase de définition qui donne la limite du terme. Une colonne "Chapitre" avec un lien vers l'ancre où il apparaît.

## Vérifier dans le site

`npm run check` lance le formatage, les tests, le build et les contrôles (mise en page, dates, cours privés). Le rendu se vérifie dans Helium (`/Applications/Helium.app/Contents/MacOS/Helium`), en largeur mobile (390 px) et en impression quand le cours a une version imprimable.
