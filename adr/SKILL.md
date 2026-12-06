---
name: adr
description: Enregistrer les décisions d'architecture prises pendant une session de développement, sous forme d'ADR structurés (format inspiré de Michael Nygard).
model: haiku
---

# Architecture decision records
Durant une session de développement, enregistre les choix d'architecture. Cette skill produit des ADR structurés selon un format inspiré de Michael Nygard, donné dans la section `## Format ADR`.

## Où ranger les fichiers
Dans `docs/adr/`, créer le dossier s'il est absent. Un fichier par décision, nommé `NNN-titre-en-kebab-case.md`.

Lister le dossier avant d'écrire : le numéro est celui du plus grand existant, plus un. Les numéros ne sont pas réattribués, même si un ADR est refusé.

## Niveau de détail
Adapter au coût du retour en arrière. Un choix difficilement réversible se développe : contexte, alternatives comparées, conséquences. Un choix de bibliothèque tient en quelques lignes. Dans les deux cas, donner un contexte et au moins une conséquence négative.

## Guide de rédaction
Rester court dans le but de réduire le temps de relecture. Écrivez simplement, préférez la formulation la plus ordinaire. Dites ce qui est, pas ce qui n’est pas. Énoncez chaque idée une seule fois. Supprimez tout mot dont le retrait ne change rien. Préférez le concret à ce qui impressionne : nommez le fichier, le nombre, le mécanisme. La structure suit le contenu. Le texte doit être compréhensible par une personne qui découvre le sujet. Ajoutez un commentaire uniquement s’il apporte ce que le code ne peut pas montrer.

Règles fixes : aucun tiret cadratin, aucun point-virgule dans la prose, aucun point médian Unicode comme séparateur. Les flèches (-> ou →) sont acceptables comme raccourcis délibérés, pas comme décoration.

Chaque entrée illustre une catégorie de formulations à reconnaître et à repenser. Ne conservez un terme signalé que s’il est réellement nécessaire, s’il désigne exactement le cas décrit et si aucune formulation simple ne convient :

- Le jargon employé pour son effet, sauf lorsque le contexte exige réellement le terme : « load-bearing », « smoking gun », « smoke test », « footgun », « blast radius », « drift seam », « cutover », « gate off », « the knob », « hangs off N knobs », « fails closed/open », « typed forward », « persistence contract », « when it lands », « when it bites », « under the hood », « deep dive ». Le pire exemple : « an honest footgun, load-bearing when it lands ».
- Les expressions improvisées avec des traits d’union (« genuine-need », « caught-in-the-wild », « mixed-units », « de-jargoned », « seven-value »). C’est le signe le plus fréquent : vérifiez chaque qualificatif composé avec des traits d’union et exprimez l’idée en mots simples. Conservez les termes consacrés et les identifiants exacts du code.
- La négation suivie d’une révélation (« ce n’est pas X, c’est Y »), les ajouts négatifs en fin de phrase (« , pas X. », « , pas de X non plus. » lorsque l’affirmation suffit à transmettre le fait), les constructions parallèles martelées (« Pas X. Pas Y. Juste Z. ») et les questions auxquelles on répond soi-même.
- Les mots qui donnent artificiellement du poids au propos (« crucial », « robuste », « explorer en profondeur », « tirer parti de »).
- Les tournures qui évitent « être » et « avoir », comme « sert de » ou « représente un ».
- Les absolus dramatiques (« jamais », « toujours », « ne peut pas ») lorsqu’une simple négation suffit à énoncer le fait.
- Les formules de remplissage (« il convient de noter »), les conclusions annoncées et les introductions qui promettent une révélation.
- Le ton de conversation dans les livrables et les traces de la session de travail, comme les intitulés du plan.
- Les attributions vagues, les problèmes désignés par une simple étiquette sans préciser leur mécanisme et les appellations inventées.


## Format ADR

``` markdown
---
author :  <!-- dev name or agent -->
status : <!-- VALIDATED | REFUSED | ONGOING -->
related : <!-- path to related ADR, sinon vide -->
---

# NNN - Titre de la décision

## Context
Quelle est la raison de l'ADR, décision ou changement.

## Decision
Exposer ce qu'on change, proposition d’actions à faire pour le changement.

## Benchmark  <!-- si nécessaire -->
Alternatives considérées pour ce choix.

## Consequences
Les avantages et les inconvénients, les gains ou les pertes, il y a toujours des pertes.
```
