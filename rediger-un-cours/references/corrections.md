# Corrections relevées dans l'historique de Carnet

Ces règles viennent de la lecture des diffs du dépôt `carnet-de-dev`, de septembre à novembre 2026. L'auteur y réécrivait des cours générés par IA. Chaque règle donne le nombre approximatif de corrections observées et un exemple avant/après tiré d'un commit. Les plus fréquentes viennent en premier.

Le style de phrase (style télégraphique, phrases sans verbe, jargon non défini, calques de l'anglais) relève de `redaction-francaise` et n'est pas repris ici.

## 1. Couper les précautions sur des cas que l'exercice ne pose pas

Environ 35 corrections dans le cours POO, toutes appliquées dans `abbfda3`.

Le texte généré termine chaque explication par une liste de ce que l'exemple ne fait pas : pas de formulaire, pas de réseau, pas de concurrence, pas de transaction, pas de stockage distant. L'apprenant n'a rien demandé de tout ça. Une limite reste seulement si elle explique un comportement qu'il peut observer en lançant l'exemple.

- Supprimé : "Le programme ne gère ni paiement, ni appels concurrents, ni transactions distribuées."
- Gardé : "Les données disparaissent à chaque exécution." L'apprenant le constate en relançant le programme.
- Supprimé : "Adapter ne fournit ni réservation atomique ni protection contre deux demandes simultanées."
- Gardé : "Une disponibilité lue ne réserve aucune place."

## 2. Retirer la logistique de séance

Plus de 40 corrections (`8ef96b4`, `8091691`, `7f8e738`, `ded79ea`).

Le cours se lit seul, des semaines après la séance. Les durées, les jours, les horaires, l'animateur, le Discord, les binômes et les rotations de groupe n'y ont pas leur place. "À rendre" devient "Vérifier votre travail". Seul un atelier daté, publié comme tel (Tilleul), garde son horaire.

- `Durée : 55 minutes, puis 25 minutes de mise en commun. Fichier : ...` devient `Fichier : exercises/tp-1.md.`
- `Montrez votre premier problème au formateur avant midi.` devient `Comparez vos observations avec la liste ci-dessous après votre premier passage.`
- `Demande à un binôme de réécrire` devient `Réécris`.
- `### Cet après-midi dans Figma` devient `### Construire la maquette dans Figma`.

## 3. Écrire un cours qui se suffit à lui-même

Environ 8 corrections (`7f8e738`, `8091691`).

Ne pas renvoyer aux slides, à "l'étape 6 du projet" ni à "ce que vous coderez mercredi". Si une notion vient d'ailleurs, le cours l'explique ou donne le lien vers la page qui l'explique.

- `Les slides d'accessibilité présentent Pierre,` devient `Pierre est un...`.

## 4. Supprimer le méta-discours et le méta-pédagogique

Environ 27 corrections (`6d2579d`, `abbfda3`).

Retirer les phrases qui annoncent le chapitre, présentent un tableau, justifient le statut des exemples, listent les critères d'évaluation ou répètent qu'une solution simple peut suffire. Cette dernière idée se dit une fois, dans l'introduction du cours. L'index POO la répétait quatre fois.

- `Ce chapitre explique comment lire et utiliser ces objets. [...] Les exemples sont autonomes et se lisent séparément.` devient `On commence avec des créatures qui se présentent, avancent et se reposent, puis on retrouve ces notions dans l'application.`
- `Le tableau suivant récapitule le rôle de chaque étape.` devient `Chaque étape a un rôle distinct dans ce trajet.`
- Supprimé : `L'évaluation porte sur les règles préservées et le raisonnement, pas sur le nombre de patterns ajoutés.`

## 5. Présenter une source par ce qu'elle apporte

Environ 30 corrections (`421c372`, `c9f7793`, `6d2579d`, `abbfda3`).

- Une phrase dit ce que la source montre. Pas de lecture guidée ("Lisez les sections... Repérez... Pour chaque sous-classe, écrivez...") ni de questions préalables numérotées : `abbfda3` en retire 17.
- La source s'intègre à la phrase : "comme le rappelle Google dans sa [présentation de robots.txt](...)" plutôt qu'un lien isolé en fin de paragraphe.
- Citer exactement : auteur, titre, année, lien officiel. Le lien nu devient un lien nommé. Un PDF hébergé sans droit ou un lien Z-Library est remplacé par l'éditeur, le DOI ou une version gratuite légale.
- Vérifier l'attribution. `Don Norman a documenté que...` devient `En 1995, Masaaki Kurosu et Kaori Kashimura ont montré que...`.
- Ne pas critiquer une source dans le cours. Une source dont les exemples demandent des corrections (SQL par concaténation) sort de la sélection.
- Les biographies, les présentations de livres et les comparaisons avec d'autres langages (Java, Pascal, Python) vont en bibliographie ou disparaissent.
- En accessibilité, citer le critère RGAA numéroté avec un lien vers son ancre (`accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#11.9.2`). Le W3C sert pour les motifs ARIA et les démos.
- Une traduction porte la mention `_Traduit et adapté de [Refactoring.Guru](url)._`.

## 6. Partir d'un problème concret du fil rouge

Environ 10 corrections (6 séances POO, `559f57e`, `2c84cc9`).

Une séance commence par une demande sur le programme du fil rouge, avec un chiffre. Elle montre la solution directe en quelques lignes, puis dit pourquoi elle coince quand arrive un cas nommé. La notion vient après, en deux phrases. Un autre domaine (boutique, restaurant) ne sert qu'au transfert, dans les fiches et les projets facultatifs. Un atelier ouvre sur un brief et y revient à la fin, avec une réponse modèle.

- Avant : `Strategy rend plusieurs algorithmes interchangeables derrière un contrat commun. [...] Une commande de restaurant additionne ses articles...`
- Après : `Le programme des ateliers applique le prix du catalogue à chaque réservation. Vous allez y ajouter un tarif solidaire...`, puis `Elle fonctionne pour deux tarifs. Pourtant, chaque nouveau tarif, étudiant ou groupe, ajoute une branche dans reserver...`

## 7. Un seul fil rouge, et chaque chapitre se lit seul

Environ 20 blocs réécrits (`abbfda3`, passe SQL). Règle précisée par l'auteur en novembre 2026.

Un cours a un fil rouge, pas deux concurrents. Le cours SQL a remplacé ses deux schémas par celui de l'Atelier (5 tables). Un exemple court peut accompagner le projet d'atelier, comme Inès et son snack à côté de la MJC des Tilleuls, s'il garde le même rôle dans tout le cours.

Le fil rouge reste un décor commun, pas un projet à suivre dans l'ordre. Chaque chapitre de théorie repart d'un état connu, comme les séances de patterns qui partent d'une copie du programme de départ. Un chapitre se relit donc seul, des semaines plus tard, et un modèle d'embedding qui découpe le cours ne mélange pas la théorie avec les étapes d'un projet.

Un projet qui se construit sur plusieurs chapitres sort du cours et devient un atelier séparé, comme le mini-framework sorti du cours POO ou l'atelier SSG. Le cours renvoie à l'atelier, et l'atelier liste les chapitres de cours à lire avant.

## 8. Une consigne donne le fichier, l'endroit et le résultat attendu

Environ 15 corrections (`218c243`, `abbfda3`, `13-entrainement`).

- Remplacer "en vous inspirant de" ou "le tutoriel détaille cette étape" par le code complet à écrire et l'endroit où le mettre : "Dans `reserver`, ajoutez `this.#notifier("confirmation", reservation)` juste après `this.#notifications.push`."
- Donner la valeur attendue : "`new TarifEtudiant().appliquer(2001)` doit valoir 1 401."
- Après une commande, montrer la sortie ou l'erreur exacte, et ce qu'il faut y regarder : `[InvalidContentEntryDataError] ressources → … type: Invalid option…`.
- Le code que l'apprenant écrit est donné en entier. Une configuration maintenue ailleurs, qui vieillit (un workflow GitHub Actions de 25 lignes), passe par un lien vers la documentation officielle.

## 9. Alléger les exercices

Environ 14 corrections (`8091691`, `7f8e738`, `c9f7793`).

Un atelier fixe des résultats attendus et l'outil pour les vérifier, sans marche à suivre détaillée. Pas de gabarit de fiche à recopier, pas de nom de fichier imposé sans raison, un seul livrable. Les étapes numérotées restent quand elles décrivent un geste dans un outil et un résultat observable : "Changez-la temporairement de `#c2410c` à `#1d4ed8` : les deux fonds doivent devenir bleus."

- `Rendu : 2 personas, dans la section "3. Persona", avec une décision à tester pour chacun.` devient `Rendu : une fiche persona dans votre fichier d'équipe.`
- Un gabarit de 40 lignes ("Loi de Fitts / Respectée : oui, non...") est supprimé.

## 10. Retirer du code ce qui n'enseigne pas la notion

4 corrections dans Observer et Strategy (`6d2579d`).

Pas d'`Object.freeze`, de `Readonly<>`, de liste d'erreurs dédiée ni de validation annexe quand elles ne servent pas le pattern étudié. La gestion d'erreur tient en une ligne (`console.error`).

- Avant : `type Evenement = Readonly<{ ...; reservation: Readonly<Reservation> }>` et un tableau `#erreursNotifications`.
- Après : `type Evenement = { type: ...; reservation: Reservation };` et `console.error("Réaction en échec :", erreur)`.

## 11. Séparer le fait de la croyance

Environ 23 corrections (`2257388`, `7f8e738`, `60e0ca3`).

- Ne pas présenter une croyance de métier comme un fait. `Tradition, sérieux, élégance` pour une police serif devient `Titres ou texte courant, selon le dessin de la police`. `Deux parcours du regard reviennent souvent` devient `Les parcours en F et en Z donnent des repères, sans imposer un ordre de lecture`.
- Marquer comme hypothèse ce qui est supposé : `Si l'émotion est supposée, notez-la comme une hypothèse.`
- Écrire le fait vérifiable plutôt qu'une métaphore : "une barre qui ment" devient "La progression affichée doit correspondre aux étapes restantes".
- Une donnée chiffrée porte sa source et sa date : "Au 1er octobre 2026, le site officiel annonce...". Les prix, benchmarks et noms de modèles qui vieillissent vite sortent du cours (`2db2308`).

## 12. Garder le terme que l'apprenant verra dans l'outil

Environ 44 corrections (`60e0ca3`).

Utiliser le mot affiché par l'outil ou employé par le métier (frame, canvas, labels, user flow, driver). À la première occurrence, ajouter l'équivalent entre parenthèses et en italique : "au-dessus de la ligne de flottaison (*above the fold*)", "pilote, ou *driver*". Fixer le sens d'un mot ambigu : "Dans ce cours, *maquette* désigne la maquette graphique." Corriger une définition trop simple : "Une frame est un écran" devient "un cadre qui contient des éléments. Elle peut représenter un écran entier, mais aussi un bouton ou une carte".

## 13. Guillemets droits et italique

229 lignes corrigées dans `60e0ca3`.

Dans les cours, les citations, les libellés d'interface et les titres cités prennent des guillemets droits "...". Un mot employé comme terme ou un mot étranger passe en italique, sans guillemets.

- `"Écris du bon code" ne change rien`
- `Dans ce cours, *maquette* désigne`

## 14. Une forme d'adresse par cours

Environ 50 corrections (`421c372`, `abbfda3`).

Chaque cours choisit "tu" ou "vous" et s'y tient. Docker est passé de "ton" à "votre", lire-une-codebase de "vous" à "tu". Les consignes sont à l'impératif, les explications peuvent utiliser "on". Le "nous" disparaît, sauf pour une construction commune ("Nous allons construire un petit framework").

## 15. Pas d'image générée décorative

`8eaa457`, `db4c649`, `6d882c5`, `7f8e738`.

Les images générées avec `alt=""` ont été retirées. Elles sont remplacées par des images réelles et créditées (capture de Smalltalk, Murmur Plot), ou par un schéma qui montre la notion. L'ASCII art devient un schéma HTML/CSS ou Mermaid. Une capture d'écran annotée porte des repères numérotés, repris dans une liste numérotée.

## 16. Des titres qui nomment le contenu

Environ 12 corrections.

Un titre de section dit ce que la section fait, souvent à l'infinitif. Pas de question rhétorique.

- `C'est quoi docker ?` devient `Docker en bref`.
- `Pourquoi c'est important` devient `Pourquoi trier le contexte`.
- `L'activité` devient `Atelier : dessiner le parcours du persona`.
- Un titre renommé garde son ancienne ancre avec `<span id="...">`, pour ne pas casser les liens.

## 17. Hiérarchiser le parcours et rattacher au web

Environ 10 corrections (`abbfda3`).

- Distinguer le parcours essentiel des approfondissements, et dire quoi lire en cas de manque de temps : "Si vous manquez de temps, lisez S et D".
- Rattacher la notion à ce que l'apprenant connaît déjà en web : `HTMLButtonElement` hérite de `EventTarget`, `addEventListener` applique Observer, les middlewares de Hono décorent `fetch`.
- Retirer une taxonomie qui n'aide pas à choisir (la colonne "Famille GoF" d'un tableau problème/pattern).
- Ne pas dupliquer un contenu entre cours. Les user stories vivent dans `stories-backlog/_user-stories.md` et les autres cours l'incluent avec `<!-- include stories-backlog/_user-stories.md -->`.
