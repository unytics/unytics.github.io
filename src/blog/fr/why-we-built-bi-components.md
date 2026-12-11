---
title: "Les graphiques sont partout dans les assistants d'IA. Pourquoi nous avons quand même construit BI Components"
description: "Claude, ChatGPT et les éditeurs de BI affichent désormais des tableaux de bord vivants dans une conversation. Dans la plupart des cas, il ne faut rien construire. Voici le cas où rien ne convenait, et pourquoi notre réponse est devenue : des dashboards en code, que n'importe quel client écrit et auxquels n'importe quel moteur répond."
date: 2026-12-11
---

# Les graphiques sont partout dans les assistants d'IA. Pourquoi nous avons quand même construit BI Components

Demandez à un assistant d'IA un graphique de vos ventes. Il y a un an, vous obteniez une image. Aujourd'hui, vous obtenez un tableau de bord vivant.

[Claude Data](https://claude.com/changelog/claude-data-generally-available) est disponible pour tous depuis le 10 novembre 2026 : chaque graphique porte sa requête, et la rejoue à l'ouverture. Le [Data agent de ChatGPT](https://openai.com/index/put-data-to-work/) construit des tableaux de bord rafraîchissables sur votre entrepôt. Et depuis que [MCP Apps](https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/) fait partie du protocole, en janvier, Metabase, Hex, Databricks et d'autres affichent leurs propres graphiques dans la conversation.

Dessiner le graphique n'est plus le plus difficile. Trois questions le sont :

* **D'où viennent les chiffres ?** De vos définitions, ou d'un SQL que le modèle vient d'écrire ?
* **Avec quels droits ?** Ceux de la personne qui regarde, de celle qui a partagé, ou d'un compte de service ?
* **Où vit le tableau de bord ?** Seulement dans l'assistant, pour ceux qui y ont un compte ? Ou aussi dans votre propre application ?

---

## Dans la plupart des cas, ne construisez rien

Je le dis d'abord, parce que c'est ce que je conseille en mission.

* **Vos lecteurs ont déjà Claude ou ChatGPT au travail ?** Prenez Claude Data ou le Data agent de ChatGPT. Investissez dans les requêtes certifiées et dans une couche sémantique (dbt, Cube, Looker).
* **Toutes vos données sont sur une seule plateforme ?** Prenez son agent et son embarqué : Looker, Databricks, Snowflake, Power BI.
* **Vous avez un outil de BI que vos lecteurs aiment ?** Branchez son serveur MCP. Les lecteurs gardent leurs droits, l'assistant gagne vos tableaux de bord.
* **Un analyste explore un fichier, une fois ?** Laissez le modèle dessiner. C'est très bien.

---

## Le cas où rien ne convenait

Le premier client est un grand réseau de distribution. Le besoin semblait simple : ajouter une interface conversationnelle à l'application que ses équipes utilisent tous les jours. Chaque contrainte éliminait une famille de produits.

* **Des milliers de lecteurs, sans compte.** Directeurs de magasin, directeurs régionaux, siège. Aucun compte sur l'entrepôt, sur un outil de BI, ni sur un assistant. Tout ce qui vit dans l'assistant tombait.
* **Des droits portés par l'application.** Un directeur de magasin voit son magasin, un directeur régional sa région. Ces droits existent déjà, dans la session de l'application. Les recopier en attributs d'utilisateur chez un éditeur, c'est créer une deuxième source de vérité.
* **Le moteur de métriques de l'entreprise.** Un calendrier commercial, des magasins comparables, certaines requêtes sur Snowflake, d'autres sur DuckDB. Aucune plateforme ne reprend cela sans migration.
* **Pas de prix par siège.** Avec une hypothèse modeste, 3 000 lecteurs à 20 € par mois, c'est 720 000 € par an pour afficher des chiffres que l'entreprise possède déjà.

Nous avons donc construit la pièce manquante : des balises HTML qui posent des questions, répondues par le moteur de l'entreprise. Le modèle écrit les balises. Le moteur écrit les chiffres.

---

## Puis les assistants ont rattrapé le sujet

Une fois les tableaux de bord dans Claude devenus banals, la question suivante était évidente. Peut-on construire un tableau de bord dans une conversation, et le retrouver le lendemain dans l'application ? Et l'application peut-elle continuer à servir des lecteurs sans compte d'assistant ?

La réponse facile, c'est une deuxième pile : des tableaux de bord refaits pour chaque assistant, les définitions et les droits écrits deux fois. C'est exactement la divergence que nous avions évitée. Nous avons donc gardé les balises comme langage commun, et laissé le moteur là où il était.

---

## Des dashboards en code. N'importe quel client les écrit, n'importe quel moteur y répond.

C'est ce qu'est [BI Components](https://unytics.io/bi-components/) aujourd'hui : le langage des dashboards entre votre IA et vos données. Écrit une fois — dans une conversation, dans votre code ou par votre application — un dashboard s'ouvre partout, sur le moteur que vous avez déjà.

**Un tableau de bord, c'est quelques balises HTML.**

```html
<score-card measure="chiffre_affaires" compare="year"></score-card>
<bar-chart measure="chiffre_affaires" by="region"></bar-chart>
```

Ni SQL ni chiffres : des noms. C'est comme SQL : n'importe quel outil l'écrit, n'importe quelle base y répond. Claude ou ChatGPT écrivent les balises dans une conversation. Un développeur les écrit dans une page. L'application peut les générer.

**N'importe quel moteur y répond.** Supabase, Cube, MetricFlow ou le dbt Semantic Layer derrière un petit hôte Python, DuckDB dans le navigateur sur un fichier, ou votre propre moteur par un [contrat documenté](https://unytics.io/bi-components/reference/query-contract/). Vos définitions, vos périodes comparables, les droits de la personne qui regarde. Rien à migrer.

**Notre application n'a pas de client MCP.** Ses pages appellent une API HTTP ; les assistants atteignent le même moteur par un serveur MCP. C'est un choix : MCP est la porte des assistants, pas celle de l'application.

**Un tableau de bord construit dans une conversation en sort.** Demandez à Claude un tableau de bord vivant : il écrit un artefact fait de balises, qui demande ses chiffres à votre serveur. Demandez-lui de l'enregistrer : le même HTML est gardé dans votre plateforme. Il devient une page de votre application, pour toute personne que votre application connecte.

Ce qu'écrit un modèle tourne dans un cadre isolé, sans réseau. Il peut seulement demander des chiffres, et votre moteur vérifie chaque requête. Le navigateur est une première ligne ; [la frontière, c'est votre moteur](https://unytics.io/bi-components/guides/security/).

---

## La preuve publique

[Open Data Analytics](https://opendata.unytics.io) fait tourner ce chemin en public, sur des données ouvertes. Le 11 décembre 2026, dans Claude, son connecteur a répondu aux requêtes, Claude a écrit un artefact BI Components vivant, puis l'a proposé à la galerie. La pull request a été relue et fusionnée. Le tableau de bord est maintenant [une page publique](https://opendata.unytics.io/artifacts/paris-prix-m2-petits-grands-2025/) : le même HTML, hors de Claude.

C'est testé dans Claude. ChatGPT prend en charge le même standard, mais nous ne l'avons pas encore testé.

---

## Ce que BI Components ne fait pas

* **Ce n'est pas un outil de BI.** Pas d'éditeur, pas de planification, pas de comptes utilisateurs. Il met des tableaux de bord dans les applications que vous avez déjà.
* **Il vous faut un moteur.** Votre couche sémantique, dbt, Cube, ou au minimum un fichier de mesures. Et c'est votre moteur qui applique les droits : s'il ne le fait pas, personne ne le fait.
* **Le serveur d'exemple est un exemple.** Il n'a pas encore d'authentification côté MCP. C'est le prochain chantier.
* **Il est jeune.** Un utilisateur en production. Je préfère le dire.
* **Si tous vos lecteurs ont Claude, Claude Data fait mieux**, sans rien à installer. Les [comparaisons](https://unytics.io/bi-components/compare/) disent quand choisir autre chose.

---

## Pourquoi nous avons fait ce choix

Les assistants changent chaque trimestre. L'an dernier, une image. Cet automne, un tableau de bord vivant. L'an prochain, autre chose. Le client qu'utilisent vos lecteurs ne cessera pas de changer.

Ce qui ne doit pas changer, c'est d'où viennent les chiffres, et qui a le droit de les voir. Nous avons donc mis la valeur là où elle dure : dans le moteur que l'entreprise a déjà, ses définitions et ses droits, écrits une fois. Et dans des tableaux de bord qui sont du code, gardés par l'entreprise, qui s'ouvrent dans Claude aujourd'hui, dans l'application demain, et dans ce qui viendra ensuite.

Posez-vous la question pour votre propre organisation : **si vous changiez d'assistant demain, vos tableaux de bord et leurs définitions vous suivraient-ils ?**

---

*Vous devez mettre des chiffres fiables sous les yeux de milliers de lecteurs, avec ou sans IA ? [Parlons-en lors d'un échange data de 30 minutes](https://unytics.io/book-meeting/).*
