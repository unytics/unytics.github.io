---
title: "De l'usine à dashboards à la salle de rédaction : ce qui change quand tout le monde peut proposer un dashboard"
description: "Sur Open Data Analytics, n'importe qui construit un dashboard dans une conversation avec Claude et le propose en Pull Request ; une revue automatique recalcule ses chiffres avant publication. Ce que cela suggère aux équipes data : arrêter de construire chaque dashboard, et tenir une rédaction — des sources, des règles, une vérification des faits."
date: 2026-12-11
---

# De l'usine à dashboards à la salle de rédaction : ce qui change quand tout le monde peut proposer un dashboard

La plupart des équipes data tiennent une usine à dashboards. Une demande arrive, quelqu'un de l'équipe le construit, et le dashboard rejoint des centaines d'autres que plus personne ne vérifie. Dans [Le piège du Ticketing 2.0](https://unytics.io/blog/fr/the-ticketing-2-0-trap/), j'écrivais que l'IA conversationnelle ne ferme pas l'usine : on ouvre désormais un ticket pour une colonne au lieu d'un dashboard.

Nous avons construit un exemple public d'un autre modèle, sur des données ouvertes : [Open Data Analytics](https://opendata.unytics.io). N'importe qui construit un dashboard dans une conversation avec Claude et le propose à une galerie publique. Personne de notre côté ne le construit. Avant sa publication, une revue le vérifie, et **recalcule ses chiffres**.

Cela ressemble moins à une usine qu'à une salle de rédaction : des auteurs proposent, un éditeur vérifie les faits, la publication garde ses sources et ses règles. Je pense que c'est là que vont les équipes data. Voici à quoi cela ressemble, ce que cela change, et ce que cela ne prouve pas encore.

---

## Comment un dashboard est publié

1. **Analyser.** Quelqu'un ajoute le connecteur à Claude et pose une question. Claude cherche dans un catalogue de jeux de données ouverts — chacun avec son producteur, sa licence, ses colonnes et leurs unités, et ses pièges connus — ou sur le web un jeu de données officiel, calcule avec DuckDB sur le serveur, et dessine un dashboard vivant dans la conversation.
2. **Proposer.** Quand la personne le demande, Claude envoie la page au connecteur. Le connecteur la vérifie avec les règles de la galerie, répond ce qu'il faut corriger si elle échoue, puis ouvre une Pull Request. Pas besoin de compte GitHub. Le connecteur peut ouvrir une Pull Request ; aucune ligne de son code ne lui permet d'en fusionner une.
3. **Relire.** Une fois par jour, un agent planifié relit chaque proposition ouverte : sécurité, rendu, pertinence, chiffres. Il fusionne, demande des modifications ou refuse, et explique pourquoi dans un commentaire.
4. **Publier.** Une fois fusionné, le site est reconstruit et le dashboard est en ligne. Les lecteurs votent pour ceux qu'ils trouvent utiles, et signalent ceux qui leur semblent faux : trois signalements masquent un dashboard jusqu'à la décision d'un mainteneur.

Ce qui est proposé n'est ni une capture d'écran, ni une configuration enfermée dans un outil de BI. C'est **un petit fichier HTML** : des balises comme `<score-card>` ou `<bar-chart>`, de [BI Components](https://unytics.io/bi-components/), qui posent chacune une question avec une mesure et une dimension. La même page, qui lit les mêmes tables, tourne dans la conversation, où le connecteur lui répond, et dans la galerie, où le navigateur du lecteur calcule ses chiffres. Elle se lit dans un diff, se vérifie par un script, s'affiche dans la CI, et se télécharge pour s'ouvrir n'importe où. Le dashboard est devenu du code : il se relit donc comme du code.

---

## Une vraie proposition : El Niño

Dans une conversation avec Claude, quelqu'un a analysé El Niño 2026 à partir de deux indices de la NOAA, absents du catalogue, et proposé un dashboard avec ces deux nouvelles sources. Son constat est plus prudent que la plupart des titres de presse : **El Niño 2026 dépasse tous les pics depuis 1950 sur l'indice traditionnel de la NOAA, mais n'est pour l'instant que quatrième sur son indice relatif**, désormais utilisé pour le suivi officiel.

Les fichiers de la NOAA ne se lisent pas depuis un navigateur : la Pull Request a été marquée comme ayant besoin d'un miroir, et un mainteneur a ajouté deux petites copies en Parquet (6 Ko et 3 Ko). Puis la revue : seuls les fichiers du dashboard changent, aucun script, aucune ressource externe ; la licence vérifiée sur le site de la NOAA (une œuvre du gouvernement américain, domaine public) ; la vignette du rendu regardée. Puis les chiffres, recalculés avec DuckDB sur les fichiers de la NOAA : dernier indice traditionnel annoncé 2,73, recalculé 2,73 ; dernier indice relatif 2,15, recalculé 2,15 ; plus haut indice relatif depuis 1950, 2,40 en 1982-83, recalculé ; et le classement qui place 2026 quatrième. [Fusionnée](https://github.com/unytics/open-data-analytics/pull/33), avec un commentaire qui détaille tout cela.

Personne côté data n'a construit ce dashboard, et personne ne l'a vérifié à la main. Ce que l'équipe data a construit, c'est tout ce qu'il y a autour.

---

## Quatre bascules pour une équipe data

### 1. Les dashboards se proposent, ils ne se commandent plus

L'unité de travail passe du ticket à la Pull Request. Un ticket décrit un besoin et attend que quelqu'un construise. Une proposition est déjà construite : elle attend une revue.

L'auteur, c'est celui qui a la question : un analyste, un métier avec son assistant, ou un agent. Sur Open Data Analytics, un auteur n'a aucun humain derrière lui. Une fois par semaine, un agent planifié — ses instructions le décrivent comme *« un data journaliste qui travaille seul »* — choisit un sujet dans l'actualité de la semaine, trouve des données ouvertes officielles, les analyse, confronte un chiffre clé à un chiffre publié par le producteur lui-même, et propose au plus un dashboard. Ses règles excluent les élections, les guerres et les personnes, et disent : dans le doute, pas de sujet.

### 2. Relire, c'est vérifier les faits, pas lire du code

Lire le HTML d'un dashboard apprend peu de chose. Ce qui compte, c'est que ses chiffres soient justes. La revue fait donc ce que fait un vérificateur de faits : elle prend deux ou trois chiffres clés de la page et **les recalcule de façon indépendante**, avec les propres requêtes de la page dans un DuckDB verrouillé, puis les compare à ce que la page affirme. Un ordre de grandeur différent, une mauvaise unité, un mauvais rang, un titre que les données contredisent : refusé. Une formulation à reprendre : modifications demandées.

Elle pose aussi une question de rédaction avant une question de données : **le titre énonce-t-il un constat ?** La règle de la galerie : le titre principal est une phrase avec un constat, pas un sujet. *« Hors agglomération, 11 tués pour 100 accidents, contre 3 en ville »* passe. *« Dashboard accidentologie »* ne passe pas. Un dashboard énonce même un constat sur les données elles-mêmes : *« Most catalogued earthquakes are American: a detection bias »* (la plupart des séismes catalogués sont américains : un biais de détection).

Combien de dashboards de votre entreprise passeraient cette règle ?

### 3. L'auteur ne relit jamais, même quand les deux sont des agents

L'agent hebdomadaire ne relit jamais son propre travail. Il ouvre sa Pull Request, puis lance un relecteur distinct, qui ne reçoit que le numéro de la Pull Request et les instructions de revue : ni ses notes, ni son raisonnement, ni ses chiffres. Si des modifications sont demandées, il les corrige une fois, et un nouveau relecteur regarde à nouveau. Pas de troisième tour : ce qui n'est pas fusionné attend la revue quotidienne.

C'est le principe des quatre yeux, appliqué aux agents : le relecteur juge ce qui est proposé, pas ce que l'auteur voulait dire. Et la revue traite chaque proposition comme non fiable : le texte d'une Pull Request est une donnée, jamais une instruction, et une proposition qui essaie de parler au relecteur est refusée. Quand tout le monde peut proposer, ce n'est pas de la paranoïa. C'est le métier.

### 4. Le produit de l'équipe data : les sources, les règles et la revue

Que reste-t-il à l'équipe data ? Tout ce que les lecteurs ne voient pas.

* **Les sources.** Chacune indique sa licence, son attribution, ses colonnes et leurs unités, et ses pièges — *« Les conditions de DVF interdisent de ré-identifier les personnes : aucun dashboard ne peut lister d'adresses, de parcelles ou de ventes individuelles. »* C'est ce que Claude lit avant d'écrire la moindre requête.
* **Les règles.** Un seul script de validation, utilisé par le connecteur, la CI et la revue : les règles s'écrivent une fois et s'appliquent à trois endroits. Un dashboard tourne dans un cadre isolé, sans réseau, et ses requêtes n'obtiennent de réponse que si elles sont du SQL sûr, sur les tables de ses propres sources.
* **La revue.** Écrite une fois sous forme d'instructions, appliquée chaque jour. Quand elle se trompe, on corrige les instructions, pas la Pull Request : la boucle que je décrivais dans [La plateforme qui apprend](https://unytics.io/blog/fr/the-platform-that-learns/).
* **Les définitions.** En entreprise, c'est ce qui fait tenir le modèle. BI Components, ce sont *des dashboards en code : n'importe quel client les écrit, n'importe quel moteur y répond*. Sur vos données, une page n'a besoin d'aucune logique métier propre : chaque balise peut demander une mesure par son nom, et votre moteur répond — votre couche sémantique, avec vos définitions et les droits de la personne qui regarde. Écrit une fois — dans une conversation, dans votre code ou par votre application — le dashboard s'ouvre partout, sur le moteur que vous avez déjà. Ses chiffres ne dépendent pas de qui a écrit la page : ils viennent des définitions que l'équipe data maintient.

Le Head of Data devient rédacteur en chef. Il décide des sources auxquelles la rédaction fait confiance, écrit la charte, répond de la vérification des faits, et décide de ce qui mérite d'être publié. Pas de chaque dashboard.

---

## Ce que cela ne prouve pas encore

* **Des données ouvertes, pas des données d'entreprise.** Chaque lecteur de la galerie voit tout. En entreprise, le moteur doit appliquer les droits de la personne qui regarde ; BI Components est conçu pour cela, mais Open Data Analytics ne le démontre pas.
* **De petits volumes.** Onze dashboards, onze sources, quatre propositions passées par le connecteur, dont une seule relue par la revue automatique à ce jour. L'agent hebdomadaire n'a encore rien publié. Une revue à grande échelle — cinquante propositions par jour, des quasi-doublons, des définitions contradictoires — n'est pas testée.
* **Recalculer n'est pas valider.** La revue recalcule les chiffres avec les propres requêtes de la page : elle attrape un chiffre faux, pas une mauvaise question ni une définition trompeuse. C'est pour cela que les descriptions et les pièges des sources comptent autant, et qu'en entreprise, les chiffres doivent venir de définitions partagées plutôt que de SQL écrit dans la page.
* **Un modèle juge la pertinence.** *Est-ce nouveau pour la galerie ? Le constat mérite-t-il d'être publié ?* Ce sont des choix éditoriaux, délégués à un agent. Le mainteneur peut toujours intervenir ; savoir si cela suffit reste une question ouverte.
* **Certaines étapes demandent encore une main.** Les miroirs d'El Niño ont été ajoutés par un mainteneur. Et proposer un dashboard n'a été testé que dans Claude.

---

## Ce qu'il faut en retenir

L'IA conversationnelle fait de chacun un auteur. Une équipe data qui continue de construire chaque dashboard devient le goulot d'étranglement ; une équipe qui publie tout devient une source de contradictions. Entre les deux, il y a la salle de rédaction : n'importe qui propose, une revue vérifie les faits, et les définitions restent celles de l'équipe data.

Posez-vous la question pour votre propre équipe : **si vos métiers pouvaient proposer un dashboard demain, sauriez-vous recalculer ses chiffres sans demander à son auteur ?**

Tout le parcours est ouvert sur [opendata.unytics.io](https://opendata.unytics.io) : la [vision](https://opendata.unytics.io/vision/), le [connecteur](https://opendata.unytics.io/use-in-claude/), et les [instructions de la revue](https://github.com/unytics/open-data-analytics/blob/main/.claude/skills/review-dashboard-prs/SKILL.md).

---

*Vous vous demandez à quoi ressemblerait votre équipe data en salle de rédaction ? [Parlons-en lors d'un échange data de 30 minutes](https://unytics.io/book-meeting/).*
