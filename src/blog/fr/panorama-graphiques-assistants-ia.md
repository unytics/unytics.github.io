---
title: "D'où viennent les chiffres ? Panorama des graphiques dans les assistants d'IA, et ce que nous avons dû construire"
description: "Claude, ChatGPT, Looker, Snowflake, Databricks, Metabase, MCP Apps : tout le monde affiche désormais un graphique dans une conversation. Le format ne fait plus la différence ; la provenance des chiffres, si. Sept familles de solutions, une grille de décision, et le cas qu'aucune ne couvrait : des milliers de lecteurs sans compte, dans l'application de l'entreprise."
date: 2026-12-09
---

# D'où viennent les chiffres ? Panorama des graphiques dans les assistants d'IA, et ce que nous avons dû construire

Demandez un graphique de vos ventes à votre assistant d'IA. En quelques secondes, vous obtenez un joli histogramme, avec une phrase de commentaire : « les ventes du Sud-Ouest reculent de 8 % ». Maintenant, posez-vous trois questions.

* **D'où vient ce −8 % ?** D'une requête sur votre entrepôt ? D'un export que le modèle a lu, puis recopié dans le code du graphique ? D'une métrique certifiée, ou d'un calcul improvisé ?
* **Qui avait le droit de le voir ?** Vous, l'auteur de la conversation ? Ou aussi le collègue à qui vous allez la transférer, et qui n'a pas accès au Sud-Ouest ?
* **Sera-t-il encore vrai demain ?** Le graphique va-t-il se mettre à jour, alors que le commentaire, lui, restera figé sur −8 % ?

Il y a un an, on se demandait encore si un assistant savait produire autre chose qu'une image. Cette question est réglée : en 2026, Claude, ChatGPT, les entrepôts, les couches sémantiques et les outils de BI affichent tous des graphiques interactifs dans la conversation. **Le format est devenu une commodité. La provenance des chiffres, non.**

Cet article fait le panorama de ce qui existe, vérifié au 9 décembre 2026 : sept familles de solutions, ce qu'elles font des données et des droits, et les tendances qui se dessinent. Je donne ensuite ma grille de décision — dans la plupart des cas, il ne faut rien construire. Puis je raconte le cas où nous avons dû construire quelque chose, et ce que c'est devenu : [BI Components](https://unytics.io/bi-components/), une bibliothèque open source.

---

## Les cinq questions à poser à n'importe quelle solution

Avant de comparer des démos, je pose toujours les mêmes cinq questions. Ce sont elles, et pas la beauté des graphiques, qui séparent les solutions.

1. **Le modèle voit-il les données ?** S'il les voit, il peut les commenter — mais elles partent chez le fournisseur du modèle, et il peut les recopier de travers.
2. **Qui applique les droits par ligne ?** L'entrepôt, avec l'identité de la personne qui a posé la question ? Celle qui a partagé le tableau de bord ? Un compte de service ? Ou la personne qui regarde ?
3. **Vivant ou figé ?** Le graphique rejoue-t-il sa requête à chaque ouverture, ou montre-t-il une photo prise au moment de la réponse ?
4. **Certifié ou improvisé ?** Le chiffre vient-il d'une définition approuvée — une métrique, une requête certifiée — ou d'un SQL que le modèle vient d'écrire ?
5. **Où peut-on l'afficher ?** Seulement dans l'assistant, pour des personnes qui y ont un compte ? Ou dans votre propre application, pour des milliers de lecteurs qui n'ont de compte nulle part ailleurs ?

---

## Sept familles de solutions

### Famille A — Le graphique calculé : une image ou un fichier

C'est l'ancêtre. Le modèle écrit du Python, l'exécute dans un bac à sable, voit toutes les lignes qu'il a chargées, et rend une image ou un fichier. C'est l'exécution de code de Claude, l'analyse de données de ChatGPT.

C'est parfait pour un analyste qui explore un fichier. C'est **figé** dès la réponse, les droits sont ceux de qui a chargé les données, et rien n'est certifié. Ce mode devient le brouillon de tous les autres.

### Famille B — La spec avec les données dedans

Le modèle (ou l'agent de la plateforme) écrit du SQL, l'exécute, puis rend une spécification de graphique qui **contient les lignes**. L'API Conversational Analytics de Looker et BigQuery renvoie ainsi un graphique en Vega-Lite ; [Snowflake CoWork](https://docs.snowflake.com/user-guide/snowflake-cortex/snowflake-intelligence) (l'ex-Snowflake Intelligence) dessine « la plupart des types de graphiques Vega-Lite » sur les vues sémantiques, et partage une conversation « comme un instantané ». Les catalogues d'interface générée comme json-render, ou un composant du Vercel AI SDK, fonctionnent de la même manière : les valeurs voyagent dans les propriétés du composant. A2UI, le standard d'interface générée de Google, passé en 1.0 le 11 novembre, va un cran plus loin : il lie les données côté serveur, pour que « les valeurs sensibles n'atteignent jamais le modèle » — mais il définit l'enveloppe, pas la provenance des chiffres.

Les droits sont bien appliqués — par l'entrepôt, avec l'identité de celui qui demande. Mais la réponse est **une photo**, et si vous voulez l'afficher ailleurs, vous affichez les chiffres d'un autre.

### Famille C — L'artefact vivant à requêtes stockées

C'est la grande nouveauté de l'automne. Le modèle explore, puis livre une page dont **chaque graphique porte sa requête**, rejouée à l'ouverture.

* **[Claude Data](https://claude.com/changelog/claude-data-generally-available)**, disponible pour tous depuis le 10 novembre 2026 : chaque graphique montre sa requête et l'heure de son dernier rafraîchissement, sur Redshift, BigQuery, ClickHouse, Databricks, Snowflake ou une application connectée. Deux fonctions en bêta changent la donne : les **requêtes certifiées**, approuvées par l'équipe data et signalées par un badge, qui peuvent reprendre les définitions de dbt, Looker ou Cube ; et le **partage en direct**, où des collègues de l'organisation voient les résultats, avec les accès de celui qui a partagé, limités aux requêtes exactes du tableau de bord. Sans partage en direct, chacun recharge les données avec ses propres connexions.
* **Le [Data agent de ChatGPT Work](https://openai.com/index/put-data-to-work/)**, annoncé le 10 septembre 2026, construit des tableaux de bord interactifs et rafraîchissables sur Snowflake, Databricks, BigQuery, Redshift, ClickHouse ou MongoDB. Les requêtes appliquent « les permissions existantes du compte connecté, y compris les restrictions de tables, de lignes et de colonnes ». Mais pour un tableau de bord publié en site, [l'aide d'OpenAI](https://help.openai.com/en/articles/20001518-using-the-data-plugin-in-chatgpt-work-and-codex) prévient : « les données utilisées dans l'analyse sont copiées dans le site publié ». Je n'ai trouvé aucun mécanisme de certification décrit.

C'est vivant, souvent gouverné, et très bien fait. Mais **cela vit dans l'assistant**, pour des personnes qui y ont un compte.

### Famille D — La référence à un résultat déjà exécuté

Une variante plus fine : l'agent exécute une requête, voit le résultat, lui donne un nom, et la vue dessine ce nom au lieu de recopier les chiffres. L'outil open source nao fait ainsi : son agent exécute le SQL, voit les lignes, nomme le résultat (`query_f0ac20cd`), et ses *stories* dessinent ce résultat. Le commentaire et le graphique parlent exactement des mêmes chiffres.

Le résultat est exécuté par le serveur, souvent au nom du propriétaire de la *story* ; il est figé par défaut et rejouable. Il s'affiche là où l'outil stocke ses résultats.

### Famille E — La question sémantique, répondue par un moteur

Ici, le modèle n'écrit **ni SQL ni données** : il écrit une question avec des noms. « Le chiffre d'affaires, par région, comparé à l'an dernier. » Un moteur de métriques y répond, avec ses définitions et avec l'identité de la personne qui regarde. C'est le `query_metrics` du serveur MCP de dbt (MetricFlow compile le SQL), le Semantic SQL de Cube, le LookML de Looker.

Le modèle ne voit rien, sauf s'il le demande. Le chiffre est celui du moteur, à chaque affichage. Et le même texte peut être montré à mille personnes : chacune voit son périmètre.

### Famille F — Le widget de l'éditeur, dans l'assistant

[MCP Apps](https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/), extension officielle du protocole MCP depuis le 26 janvier 2026, permet à un serveur d'afficher sa propre interface dans un iframe isolé de la conversation : dans Claude, ChatGPT, VS Code, Goose, et depuis sa version 0.13 dans Open WebUI, le chat open source que l'on héberge soi-même. Les éditeurs s'y sont tous engouffrés. [Metabase](https://www.metabase.com/docs/latest/ai/mcp) affiche des graphiques interactifs dans Claude, ChatGPT, Cursor et VS Code, en appliquant « les permissions de données et de collections de Metabase à chaque appel d'outil ». Databricks a sa [Genie One MCP App](https://docs.databricks.com/aws/en/ai-bi/release-notes/2026) (bêta depuis juillet), Hex, Evidence, Cube et d'autres ont la leur.

Les droits sont ceux de l'éditeur, avec l'identité OAuth du lecteur. Il faut donc **deux comptes** : un sur l'assistant, un chez l'éditeur.

### Famille G — L'agent BI de la plateforme, embarqué dans votre application

Enfin, les plateformes ouvrent leur agent et leurs tableaux de bord vers vos propres applications.

* **Looker** : les agents de Conversational Analytics [s'intègrent dans vos applications](https://cloud.google.com/blog/products/business-intelligence/looker-updates-for-agentic-bi-at-next26), en disponibilité générale depuis Next '26 (22 avril 2026).
* **Databricks** : un tableau de bord AI/BI peut être [montré à des utilisateurs externes](https://docs.databricks.com/aws/en/dashboards/share/embedding/external-embed) sans compte Databricks. Votre serveur s'authentifie comme *service principal*, obtient un jeton par lecteur qui porte un `external_value`, et les requêtes filtrent avec `__aibi_external_value`. Depuis le 3 décembre, l'application hôte peut même lire les sélections du lecteur.
* **Cube** propose des [iframes de chat et de tableaux de bord, ou une Chat API](https://cube.dev/blog/announcing-embedded-agentic-analytics), avec les politiques d'accès définies dans la couche sémantique.
* **Microsoft** répond aux questions sur les modèles Power BI directement [dans Microsoft 365 Copilot Chat](https://learn.microsoft.com/en-us/fabric/iq/connectors/microsoft-365-copilot-overview), en disponibilité générale, avec la sécurité par ligne et par objet du modèle sémantique — et des chiffres « du dernier rafraîchissement du modèle ».

C'est vivant, gouverné, et enfin hors de l'assistant. À une condition : **que vos données, votre sémantique et vos droits vivent chez cette plateforme**, et que vous en acceptiez la tarification.

### Le tableau

| Famille | Exemples | Le modèle voit les données | Qui applique les droits | Vivant ou figé | Certifié | Où l'afficher |
|---|---|---|---|---|---|---|
| **A. Image ou fichier** | Exécution de code Claude, analyse ChatGPT | Oui, tout | Celui qui a chargé les données | Figé | Non | Le chat, un fichier |
| **B. Spec avec données** | Looker et BigQuery CA, Snowflake CoWork, json-render | Oui | L'entrepôt, identité du demandeur | Figé | En amont (couche sémantique) | Le chat de la plateforme |
| **C. Artefact vivant** | Claude Data, Data agent de ChatGPT | Oui à la construction | La source, identité du lecteur ou du partageur | Vivant (ChatGPT : figé une fois publié) | Requêtes certifiées chez Claude | **Dans l'assistant**, comptes requis |
| **D. Référence à un résultat** | nao | Oui | Le serveur, souvent au nom du propriétaire | Figé, rejouable | Possible | L'outil qui stocke le résultat |
| **E. Question sémantique** | dbt `query_metrics`, Cube, LookML | Non, sauf s'il le demande | **Le moteur, identité du lecteur** | Vivant | Celle du moteur | Partout où le composant tourne |
| **F. Widget d'éditeur** | Metabase, Hex, Genie One MCP App | Selon l'outil | L'éditeur, OAuth du lecteur | Vivant | Celle de l'éditeur | **Dans l'assistant**, deux comptes |
| **G. Agent de plateforme embarqué** | Looker, Databricks, Cube, Power BI | Oui | La plateforme : utilisateur embarqué ou compte de service | Vivant | Couche sémantique de la plateforme | **Votre app**, dans l'écosystème de la plateforme |

Deux axes suffisent pour lire ce tableau : **où vit la vérité du chiffre** — dans le message, dans une requête stockée, dans un moteur interrogé à chaque affichage — et **à quelle identité on répond** — le demandeur, le partageur, un compte de service, ou la personne qui regarde.

---

## Quatre tendances

### 1. Le graphique est devenu un artefact vivant

En un trimestre, Claude, ChatGPT, Databricks (Genie Code écrit les tableaux de bord AI/BI, en disponibilité générale depuis le 23 juillet) et Snowflake ont convergé : le modèle explore et voit les chiffres, puis livre une page dont chaque graphique porte sa requête, rafraîchie, versionnée, partageable. L'image est devenue le mode brouillon.

### 2. La gouvernance passe par des requêtes certifiées et une couche sémantique exposée en MCP

Requêtes certifiées de Claude, vues sémantiques de Snowflake, *metric views* de Databricks, serveur MCP de dbt, LookML : la couche sémantique n'est plus une option, c'est **ce que l'agent appelle**. La question chaude n'est plus « le modèle écrit-il du bon SQL ? », mais « quelle requête a été approuvée, par qui, avec quels paramètres ? ».

### 3. Afficher un graphique dans l'assistant est une commodité

MCP Apps a fait de l'iframe isolé le format commun de Claude, ChatGPT et des autres. Tous les éditeurs de BI y livrent leur widget, ou le feront dans les mois qui viennent. Si votre argument est « notre graphique s'affiche dans Claude », ce n'est plus un argument.

### 4. Les droits du lecteur deviennent le vrai différenciant

Deux modèles coexistent. **L'identité du lecteur** : chacun se connecte, en OAuth, et la source applique ses droits — Metabase, Power BI, Snowflake, les artefacts de Claude par défaut. Cela exige un compte par lecteur. **L'identité du partageur ou d'un compte de service, avec des paramètres bornés** : le partage en direct de Claude, l'`external_value` de Databricks, les iframes signés. Cela déplace la sécurité vers une liste blanche de requêtes et de valeurs.

Aucune de ces plateformes ne sert des lecteurs **sans compte chez elle**, avec **les droits portés par votre propre application**, sans lui confier un jeton signé ou un compte de service.

---

## Avant de construire quoi que ce soit : ma grille de décision

Je le dis franchement, parce que c'est ce que je conseille en mission : **dans la plupart des cas, il ne faut rien construire.**

| Votre situation | Ce que je ferais |
|---|---|
| Vos lecteurs sont des collaborateurs internes, qui ont déjà Claude ou ChatGPT en entreprise | Claude Data, ou le Data agent de ChatGPT Work. Investissez dans les **requêtes certifiées** et dans une couche sémantique exposée en MCP (dbt, Cube, Looker) |
| Toutes vos données et votre sémantique sont sur une seule plateforme | Son agent et son embarqué : Genie et les tableaux de bord externes chez Databricks, Looker, Snowflake CoWork, Power BI et Copilot chez Microsoft |
| Vous avez déjà un outil de BI apprécié de vos lecteurs | Son serveur MCP et son widget (Metabase, Hex…) : vos lecteurs gardent leurs droits, l'assistant gagne vos tableaux de bord |
| Un analyste explore un fichier, une fois | Laissez le modèle dessiner (famille A). C'est le plus simple, et c'est très bien |
| Des milliers de lecteurs sans compte, dans votre propre application, sur un moteur maison ou plusieurs moteurs | Là, les plateformes ne suffisent plus. C'est le cas qui suit |

---

## Le cas qu'aucune solution ne couvrait

Cette année, j'ai accompagné **un grand réseau de distribution**. Le besoin, sur le papier, était banal : ajouter une interface conversationnelle à l'application que ses équipes utilisent tous les jours. Dans les faits, chaque contrainte éliminait une famille.

* **Des milliers de lecteurs, sans compte.** Les directeurs de magasin et d'agence, les animateurs de réseau, le siège. Aucun n'a de compte sur l'entrepôt, aucun sur un outil de BI, aucun sur Claude ou ChatGPT. Les familles C et F tombent : elles exigent un compte sur l'assistant, parfois deux.
* **Dans l'application de l'entreprise.** Les tableaux de bord devaient vivre dans le portail que les lecteurs ouvrent déjà, à côté de leurs autres outils — pas dans une conversation à part.
* **Des droits portés par la session de l'application.** Un directeur de magasin ne voit que son magasin, un directeur régional sa région. Ces droits existent déjà, dans l'application. Les recopier chez un éditeur, en attributs d'utilisateur ou en jetons de service, c'est créer une deuxième source de vérité, donc une source de divergence et de fuite.
* **Un moteur maison, sur plusieurs moteurs.** L'entreprise a son propre moteur de métriques, avec son calendrier et ses périodes comparables, qui envoie certaines requêtes à un entrepôt et d'autres à une base analytique embarquée. Aucune plateforme ne le reprend sans tout migrer chez elle : la famille G tombe.
* **Des données qui ne partent pas chez le fournisseur du modèle.** Pour une bonne partie des chiffres, la règle était nette : ils ne quittent pas l'entreprise. Les familles A, B et D, où le modèle lit toutes les lignes, tombent — ou alors avec un modèle hébergé dans le périmètre de l'entreprise.
* **Un prix par siège impossible.** Faites le calcul avec une hypothèse modeste : 3 000 lecteurs à 20 € par mois, c'est 720 000 € par an pour afficher des chiffres que l'entreprise possède déjà.

Il restait la famille E — un moteur qui répond à une question — mais aucun produit ne la livrait **dans une application à soi**, avec un modèle qui écrit les tableaux de bord et un bac à sable pour ce qu'il écrit. Nous avons donc construit cette pièce. Puis nous l'avons publiée en open source.

---

## BI Components : l'IA écrit des questions, pas des chiffres

[BI Components](https://github.com/unytics/bi-components) est une bibliothèque de balises HTML pour tableaux de bord : `<score-card>`, `<bar-chart>`, `<data-table>` et une vingtaine d'autres. Son principe tient en une formule : **l'IA doit écrire des questions, pas des chiffres.**

### Une balise pose une question, votre moteur y répond

```html
<score-card measure="chiffre_affaires" compare="year"></score-card>
<bar-chart measure="chiffre_affaires" by="region" sort-by="chiffre_affaires"></bar-chart>
<line-chart measure="panier_moyen" time="month" breakdown-by="canal"></line-chart>
```

Ce tableau de bord ne contient ni SQL ni données : seulement des noms. Ce que veut dire `chiffre_affaires`, comment se calcule une période comparable, quelle base exécute la requête et ce que ce lecteur a le droit de voir, tout cela reste dans votre moteur. Il reçoit des noms et des valeurs (« chiffre d'affaires, par région, comparé à l'an dernier »), écrit lui-même son SQL, et répond.

Le moteur, c'est le vôtre : un endpoint, un [contrat documenté](https://unytics.io/bi-components/guides/query-engine/). Il existe des branchements pour Cube, le dbt Semantic Layer et Supabase. Pas encore de moteur ? Un fichier de mesures à côté d'un CSV ou d'un Parquet suffit, interrogé dans le navigateur par DuckDB-WASM ; les balises passeront à votre moteur plus tard sans changer.

Le même texte peut être montré à mille directeurs de magasin : **chacun voit son magasin**, parce que c'est le moteur qui applique, à chaque requête, les droits de la session de l'application.

### Ce que le modèle écrit tourne dans un bac à sable

Un tableau de bord écrit par un modèle, c'est du code écrit par un inconnu et exécuté chez quelqu'un d'autre. Il tourne donc dans un iframe isolé, [sans réseau](https://unytics.io/bi-components/guides/security/) : il ne peut lire ni l'application, ni ses cookies, ni ses jetons, ni envoyer quoi que ce soit dehors. Il peut seulement *demander* des données à la page, qui vérifie chaque requête puis la transmet au moteur. Un validateur relit ce que le modèle a écrit avant affichage, et renvoie ses erreurs au modèle, qui se corrige en un tour. Les contrôles du navigateur sont une première ligne ; **la frontière, c'est votre moteur.**

### L'agent lit les chiffres, puis les dessine

Un modèle qui n'a pas vu les données ne peut pas dire « le magasin perd 8 % sur le rayon maison, surtout le samedi ». Il ne peut pas non plus choisir le bon graphique après avoir vu la forme des chiffres. Un tableau de bord sans analyse, c'est un affichage ; ce que demandent les lecteurs, c'est une conversation sur leurs chiffres.

BI Components fait donc les deux, dans cet ordre :

1. **L'agent écrit son SQL et appelle un outil**, `query_data`, en décrivant une fois les colonnes qu'il a créées : un libellé, et un format pris dans une liste courte (`eur`, `pct`, `int`, `dec`, une devise ; `pct` est une fraction, 0,08 s'affiche « 8 % »).
2. **Le serveur vérifie le SQL, l'enregistre et le signe**, puis l'exécute **avec les droits de la personne qui converse**, par le même chemin que les balises. Jamais avec un compte de service. Il rend un **identifiant signé**, lié au périmètre de droits, le schéma du résultat et des lignes bornées — quelques centaines au plus, ou un résumé.
3. **L'agent analyse et commente** les chiffres qu'il a vus.
4. **Il dessine des composants qui renvoient à ce résultat par son identifiant**, au lieu de recopier les valeurs. Le tableau de bord ne contient pas de SQL : `by` et `measure` nomment des colonnes du résultat.

```json
{ "sql": "select region, avg(panier) / avg(panier_n1) - 1 as ecart_panier from ventes group by region",
  "columns": { "ecart_panier": { "label": "Écart de panier sur un an", "format": "pct" } } }
```

```html
<p>Le panier moyen du Sud-Ouest recule de 8 % sur un an, surtout sur le rayon maison.</p>
<bar-chart query="q_7f3a2c" by="region" measure="ecart_panier" frozen></bar-chart>
```

Le commentaire et le graphique parlent des mêmes chiffres, puisqu'ils viennent du même résultat. La balise ne porte aucune valeur : le modèle n'a rien à recopier, donc rien à recopier de travers. Le graphique porte un badge **« Exploratoire »** ; une requête certifiée, appelée par son nom et ses paramètres au lieu du SQL, porterait **« Certifié »**.

### Vivant, ou figé et daté

Un commentaire est écrit à un instant donné ; un graphique vivant, lui, change. Si l'on ne choisit pas, la réponse se contredit le lendemain. Chaque composant qui renvoie à un résultat se rejoue donc de deux façons :

* **figé** (`frozen`) : il affiche le résultat enregistré, avec sa date — « chiffres du 9 décembre, 10 h ». Le commentaire et le graphique disent la même chose. Un bouton « Actualiser » repasse en vivant ;
* **vivant** : il relance la requête enregistrée avec les droits de la personne qui regarde, et les filtres de la page s'appliquent.

Un résultat figé ne s'affiche qu'à une personne du même périmètre de droits. Transférez la réponse à un collègue d'une autre région : son graphique se rejoue en vivant, avec ses propres droits. C'est le piège principal du partage, et il est fermé par construction.

### Des requêtes nommées, alignées sur les requêtes certifiées

Les requêtes nommées de BI Components reprennent la forme qu'ont éprouvée les requêtes certifiées de Claude : un appel exact, des paramètres bornés par des règles (valeurs autorisées, motifs, minimum et maximum), une description et des indications pour l'agent. Un graphique répondu par une requête certifiée porte un badge **« Certifié »** ; une vue que le modèle a écrite lui-même, pour une question que les mesures ne couvrent pas, porte un badge **« Exploratoire »**. Les deux ne se confondent jamais à l'écran : un deuxième chiffre d'affaires, calculé autrement et affiché à côté du chiffre certifié, fait plus de dégâts qu'une tentative d'intrusion.

### Dans votre application, dans Open WebUI, dans les assistants

Les mêmes balises tournent partout, avec un seul script et sans étape de build :

* **dans votre application** : une page, un portail, React, Vue, Streamlit, votre documentation ;
* **dans Open WebUI**, le chat open source que vous hébergez, avec le modèle de votre choix — y compris un modèle qui tourne chez vous, pour que les chiffres ne quittent pas l'entreprise ;
* **dans Claude et ChatGPT**, par MCP Apps, avec les droits de chaque utilisateur de la session.

Le tout est open source, sous licence MIT, sans coût par lecteur.

---

## Ce que BI Components ne fait pas

* **Ce n'est pas un outil de BI.** Pas d'éditeur de tableaux de bord, pas de planification, pas de comptes utilisateurs. Il met des tableaux de bord dans les applications que vous avez déjà ; il ne les remplace pas.
* **Il ne remplace pas votre moteur.** Il en faut un — votre couche sémantique, dbt, Cube, ou au minimum un fichier de mesures. Et c'est lui, pas la bibliothèque, qui garantit les droits : un moteur qui n'applique pas le périmètre de la session laisse tout passer.
* **Quand l'agent lit les chiffres, ils partent chez le fournisseur du modèle.** Des agrégats bornés, jamais des lignes de détail sans votre accord, mais ils partent. C'est pourquoi la lecture est désactivée tant que votre moteur ne la déclare pas, et pourquoi je la recommande d'abord avec un modèle hébergé dans votre périmètre.
* **Il ajoute de la latence.** Chaque lecture, c'est un appel au moteur et des jetons en plus. En magasin, une réponse de vingt secondes n'est plus utilisée.
* **Pour des utilisateurs internes qui ont déjà Claude, Claude Data fait mieux**, sans rien à installer. BI Components n'a de sens que dans la dernière ligne de la grille.
* **Il est jeune.** Un déploiement en production, celui du réseau de distribution. Je le dis plutôt que de le cacher.

---

## Ce que ça coûte

* **Écrire un moteur, ou en exposer un.** Si vos métriques vivent dans des requêtes éparpillées, il faut d'abord les rassembler. C'est le vrai chantier, et il est utile bien au-delà des tableaux de bord : c'est ce même moteur que votre agent appellera.
* **Écrire les droits une fois, au bon endroit.** Le moteur doit appliquer le périmètre de la session à chaque requête, et refuser par défaut. C'est plus exigeant qu'une case à cocher dans un outil de BI — mais c'est le seul endroit où ils sont écrits.
* **Tenir le vocabulaire court.** Un modèle écrit bien un petit langage. Chaque balise ou attribut ajouté « pour ce cas-là » rend la grammaire plus difficile pour lui. La discipline consiste à dire non.

---

## Ce qu'il faut en retenir

* **Le format ne fait plus la différence.** Claude, ChatGPT, les entrepôts et les éditeurs de BI affichent tous un graphique interactif dans la conversation. Ne choisissez pas une solution sur sa démo.
* **Posez les cinq questions** : le modèle voit-il les données, qui applique les droits, vivant ou figé, certifié ou improvisé, où peut-on l'afficher.
* **Dans la plupart des cas, ne construisez rien.** Lecteurs internes sur un assistant d'entreprise : requêtes certifiées et couche sémantique en MCP. Une seule plateforme : son agent et son embarqué.
* **Le cas qui reste est étroit, mais réel** : des milliers de lecteurs sans compte, dans votre application, sur votre moteur, avec les droits de votre session. Pour lui, l'IA doit écrire des questions, pas des chiffres — et quand elle doit lire les chiffres, elle les lit par le moteur, avec les droits du lecteur, puis y renvoie par un identifiant.

Posez-vous la question pour votre propre assistant : **le dernier chiffre qu'il a affiché, qui l'a écrit — votre moteur, ou le modèle ?**

---

*Sources, consultées le 9 décembre 2026 :*

* *Claude Data : [annonce de disponibilité générale](https://claude.com/changelog/claude-data-generally-available) (10 novembre 2026) et [aide « Get started with Claude Data »](https://support.claude.com/en/articles/17454700-get-started-with-claude-data).*
* *ChatGPT : [« Now everyone can put data to work »](https://openai.com/index/put-data-to-work/) (10 septembre 2026) et [aide du plugin Data](https://help.openai.com/en/articles/20001518-using-the-data-plugin-in-chatgpt-work-and-codex).*
* *MCP Apps : [annonce du 26 janvier 2026](https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/) ; Open WebUI : [notes de version 0.13.0](https://github.com/open-webui/open-webui/releases).*
* *Google : [Looker à Next '26](https://cloud.google.com/blog/products/business-intelligence/looker-updates-for-agentic-bi-at-next26) (22 avril 2026) et [rendu Vega-Lite de l'API Conversational Analytics](https://docs.cloud.google.com/gemini/data-agents/conversational-analytics-api/render-visualization).*
* *Snowflake : [documentation de Snowflake CoWork](https://docs.snowflake.com/user-guide/snowflake-cortex/snowflake-intelligence).*
* *Databricks : [notes de version AI/BI 2026](https://docs.databricks.com/aws/en/ai-bi/release-notes/2026) et [tableaux de bord pour utilisateurs externes](https://docs.databricks.com/aws/en/dashboards/share/embedding/external-embed).*
* *Microsoft : [Fabric IQ dans Microsoft 365 Copilot Chat](https://learn.microsoft.com/en-us/fabric/iq/connectors/microsoft-365-copilot-overview).*
* *Metabase : [serveur MCP](https://www.metabase.com/docs/latest/ai/mcp) ; Cube : [analytique agentique embarquée](https://cube.dev/blog/announcing-embedded-agentic-analytics) ; A2UI : [annonce de la version 1.0](https://developers.googleblog.com/en/a2ui-10-build-delightful-fast-reliable-agentic-experiences/) (11 novembre 2026).*
* *BI Components : [documentation](https://unytics.io/bi-components/), [modèle de sécurité](https://unytics.io/bi-components/guides/security/) et [code source](https://github.com/unytics/bi-components).*

---

*Vous devez mettre des chiffres fiables sous les yeux de milliers de lecteurs, avec ou sans IA, et vous ne savez pas quelle famille choisir ? [Parlons-en lors d'un échange data de 30 minutes](https://unytics.io/book-meeting/).*
