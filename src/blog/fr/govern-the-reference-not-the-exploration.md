---
title: "Chacun ses chiffres dans Claude : gouverner la référence, pas l'exploration"
description: "Les métiers explorent désormais leurs données dans Claude, et les équipes data craignent le chaos : aucune gouvernance, des chiffres différents dans chaque conversation. Interdire Claude ou ajouter un outil de BI n'y changera rien. Deux réponses, si : des définitions partagées derrière l'assistant, et une façon de promouvoir un dashboard en référence, relue comme une pull request. Open Data Analytics fait tourner cette boucle en public."
date: 2026-12-11
---

# Chacun ses chiffres dans Claude : gouverner la référence, pas l'exploration

De plus en plus de métiers ouvrent Claude quand ils ont une question sur leurs données. Ils déposent un export, branchent un connecteur, demandent un graphique, et obtiennent un dashboard en deux minutes. C'est rapide, c'est utile, et cela met les équipes data mal à l'aise.

Car la réunion suivante ressemble à ceci : trois personnes, trois conversations, trois chiffres pour le même chiffre d'affaires. L'un a retiré les retours, l'autre non, le troisième a pris l'exercice fiscal. Personne ne sait lequel est juste, ni d'où viennent les chiffres. Pour un Head of Data, c'est le sentiment de perdre le contrôle de ce qu'on a mis des années à construire : une seule version de la vérité.

Les réflexes habituels : interdire Claude, ou ajouter encore un outil de BI et demander à chacun d'y revenir. Aucun ne marche. On ne renonce pas à un outil qui répond en deux minutes, et un deuxième outil ajoute surtout un deuxième endroit où les chiffres divergent.

Je pense qu'il existe une troisième voie : **garder un seul outil pour explorer, et ajouter derrière lui une couche de gouvernance.** L'exploration reste libre et locale. La référence reste gouvernée. Cette couche a deux parties.

---

## 1. Derrière l'assistant : des définitions qu'il ne peut pas rater

Les chiffres divergent parce que chaque conversation les recalcule à sa manière. La première réponse n'est pas de contrôler la conversation, mais ce qu'elle lit.

Quand l'assistant lit un contexte partagé — les définitions de vos mesures, les dimensions que vous exposez, les droits de la personne qui demande —, il n'a plus à deviner ce que veut dire « chiffre d'affaires ». Il demande `chiffre_affaires`, et votre moteur répond avec *sa* définition, filtrée sur ce que cette personne a le droit de voir. Trois conversations, un seul chiffre.

C'est l'idée de [BI Components](https://unytics.io/bi-components/) : *des dashboards en code — n'importe quel client les écrit, n'importe quel moteur y répond.* Un dashboard, ce sont quelques balises HTML qui posent chacune une question : `<score-card measure="chiffre_affaires" compare="year">`. Claude les écrit dans une conversation, vos développeurs dans votre code, votre application peut les générer ; votre couche sémantique y répond. Écrit une fois, le dashboard s'ouvre partout, sur le moteur que vous avez déjà.

L'exploration garde sa liberté. Une balise peut aussi poser une question que personne n'avait prévue, en SQL simple sur les tables exposées, vérifié contre une liste de fonctions sûres. Et quand une page écrit sa propre vue — une jointure, un filtre, une colonne calculée —, les réponses qui en sortent sont marquées comme non certifiées, avec un badge « Exploratory » sur le graphique : le lecteur voit la différence entre une mesure que l'équipe data garantit et un calcul que quelqu'un vient d'essayer.

---

## 2. Après l'exploration : promouvoir un dashboard en référence

Des définitions partagées règlent les chiffres. Elles ne règlent pas les dashboards : des dizaines, dans des dizaines de conversations, certains excellents, la plupart jetables. Lesquels l'entreprise garde-t-elle ?

La seconde réponse vient du logiciel : **la promotion par demande de contribution.** Après avoir exploré dans Claude, n'importe qui peut proposer de promouvoir son dashboard dans un registre central de dashboards de référence. La proposition est une pull request : un petit fichier, lisible dans un diff, relu avant de devenir une référence.

La revue a deux étages :

* **D'abord une machine.** Elle vérifie les règles — sécurité, sources, rendu — et recalcule de façon indépendante les chiffres clés du dashboard, pour les comparer à ce que la page affirme.
* **Ensuite l'équipe centrale.** Elle répond aux questions qu'aucune machine ne tranche : est-ce la bonne question ? L'entreprise a-t-elle besoin de ce dashboard, ou fait-il doublon ? Mérite-t-il d'être *la* référence ?

Et la boucle continue. N'importe qui peut reprendre un dashboard de référence dans son propre Claude, l'adapter, et proposer une nouvelle version. La référence évolue par contributions, pas par tickets.

---

## L'exemple public : Open Data Analytics

Nous avons construit cette boucle en public, sur des données ouvertes : [Open Data Analytics](https://opendata.unytics.io). Voici ce qui existe aujourd'hui.

1. **Explorer.** On ajoute le connecteur à Claude et on pose une question. Claude cherche dans un catalogue de jeux de données ouverts — chacun avec son producteur, sa licence, ses colonnes et leurs unités, et ses pièges connus —, calcule avec DuckDB sur le serveur, et dessine un dashboard BI Components vivant dans la conversation.
2. **Proposer.** Quand la personne le demande, Claude envoie la page au connecteur. Il la vérifie avec les règles de la galerie, répond ce qu'il faut corriger si elle échoue, puis ouvre une pull request. Pas besoin de compte GitHub. Le connecteur peut ouvrir une pull request ; aucune ligne de son code ne lui permet d'en fusionner une.
3. **Relire.** Une fois par jour, un agent relit chaque proposition ouverte : périmètre, scripts, données personnelles, licence, rendu, pertinence, et deux ou trois chiffres clés recalculés avec DuckDB. Il fusionne, demande des modifications ou refuse, et explique pourquoi dans un commentaire. Le mainteneur peut toujours intervenir.
4. **Référence.** Une fois fusionné, le dashboard rejoint la [galerie](https://opendata.unytics.io). Les lecteurs votent, et signalent ce qui leur semble faux : trois signalements masquent un dashboard jusqu'à la décision d'un mainteneur.

Un cas réel. Dans une conversation, quelqu'un a analysé El Niño 2026 à partir de deux indices de la NOAA, absents du catalogue, et proposé un dashboard au constat prudent : **un record depuis 1950 sur l'indice traditionnel de la NOAA, mais seulement quatrième pour l'instant sur son indice relatif**, désormais utilisé pour le suivi officiel. Un mainteneur a ajouté deux petits miroirs des fichiers de la NOAA, puis la revue a recalculé les chiffres — dernier indice traditionnel annoncé 2,73, recalculé 2,73 ; dernier indice relatif 2,15, recalculé 2,15 ; le classement qui place 2026 quatrième — et l'a [fusionné](https://github.com/unytics/open-data-analytics/pull/33).

Et la boucle d'itération ? La moitié existe. **Proposer une nouvelle version d'un dashboard de la galerie fonctionne aujourd'hui** : le connecteur accepte l'identifiant d'un dashboard existant et ouvre une pull request de mise à jour, et la revue vérifie que la nouvelle version garde ou améliore celle en ligne. **Reprendre un dashboard de référence dans Claude est la prochaine étape** : le catalogue indique à Claude quels dashboards de la galerie utilisent une source, et chaque dashboard se télécharge en fichier HTML, mais aucun outil du connecteur ne remet encore un dashboard à Claude pour qu'il le fasse évoluer.

---

## Ce qui change pour l'équipe data

L'équipe data n'essaie plus de contrôler chaque conversation. Elle tient trois choses :

* **Les définitions** que lit l'assistant : mesures, dimensions, droits. C'est là que vit désormais « une seule version de la vérité » — plus dans un outil de BI, mais derrière tous les clients.
* **Les règles et la revue** des promotions : écrites une fois, appliquées chaque jour par une machine, avec le jugement de l'équipe par-dessus. Quand la revue se trompe, on corrige ses instructions, pas la pull request : la boucle que je décrivais dans [La plateforme qui apprend](https://unytics.io/blog/fr/the-platform-that-learns/).
* **Le registre** des dashboards de référence : ce que l'entreprise accepte de regarder ensemble.

Et l'exploration nourrit la référence. Une question qui revient sans cesse dans les conversations est candidate à un dashboard ; un calcul exploratoire qui reste utile est candidat à une mesure certifiée. Comme le dit le guide de BI Components : *quand une vue reste utile, faites-en une mesure.*

---

## Ce que cela ne prouve pas encore

* **Pas de mesures certifiées sur Open Data Analytics.** Ses sources sont soignées — licence, unités, pièges —, mais chaque dashboard écrit son propre SQL sur les tables, dans une liste de fonctions sûres. Les mesures certifiées sont la partie du modèle que l'exemple public ne montre pas ; sur vos données, elles viennent de votre moteur.
* **Des données ouvertes, sans droits.** Chaque lecteur de la galerie voit tout. En entreprise, le moteur doit appliquer les droits de la personne qui regarde ; BI Components est conçu pour cela, mais la galerie ne le démontre pas.
* **Recalculer n'est pas valider.** La revue recalcule les chiffres avec les propres requêtes de la page : elle attrape un chiffre faux, pas une mauvaise question ni une définition trompeuse. C'est justement pour cela que les définitions doivent vivre derrière l'assistant.
* **Un modèle juge la pertinence.** Sur la galerie, la fusion est automatique et le mainteneur intervient par exception. En entreprise, je garderais une validation humaine de l'équipe centrale sur chaque référence.
* **De petits volumes.** Onze dashboards, onze sources, quatre propositions passées par le connecteur, dont une seule relue par la revue automatique à ce jour ; aucune mise à jour proposée encore. La boucle fonctionne ; son comportement à grande échelle n'est pas testé. Et la proposition n'a été testée que dans Claude.

---

## Ce qu'il faut en retenir

Vos métiers exploreront leurs données dans Claude, que vous le vouliez ou non. L'interdire les renvoie aux exports ; ajouter un outil ajoute une vérité de plus. Gardez un seul outil pour explorer, et gouvernez deux choses : les définitions que lit l'assistant, et la façon dont un dashboard devient une référence.

Posez-vous la question pour votre entreprise : **quand quelqu'un construira demain un excellent dashboard dans Claude, comment deviendra-t-il la référence de l'entreprise — et qui vérifiera ses chiffres ?**

Toute la boucle est ouverte sur [opendata.unytics.io](https://opendata.unytics.io) : le [connecteur](https://opendata.unytics.io/use-in-claude/), la [vision](https://opendata.unytics.io/vision/) et les [instructions de la revue](https://github.com/unytics/open-data-analytics/blob/main/.claude/skills/review-dashboard-prs/SKILL.md).

---

*Vos métiers sont déjà dans Claude, et vous vous demandez comment garder une seule version de la vérité ? [Parlons-en lors d'un échange data de 30 minutes](https://unytics.io/book-meeting/).*
