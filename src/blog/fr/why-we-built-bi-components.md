---
title: "Les graphiques sont partout dans les assistants d'IA. Pourquoi nous avons quand même construit BI Components"
description: "Demander un graphique à Claude prend dix secondes. Savoir d'où viennent les chiffres, qui a le droit de les voir et où retrouver ce tableau de bord demain, c'est une autre affaire. Le cas où rien ne convenait, et pourquoi nous avons construit BI Components."
date: 2026-12-11
---

# Les graphiques sont partout dans les assistants d'IA. Pourquoi nous avons quand même construit BI Components

Lundi matin, une directrice commerciale ouvre Claude, l'assistant d'IA de son entreprise, et tape : « Montre-moi nos ventes du trimestre, par région. » Dix secondes plus tard, un graphique s'affiche, avec une phrase : « Le Sud-Ouest recule de 8 %. »

Ça marche. C'est même bluffant. Puis viennent les questions.

* **D'où vient ce −8 % ?** De la définition des ventes qu'utilise la finance, ou d'un calcul improvisé par l'IA ?
* **Qui a le droit de le voir ?** Si elle transfère ce graphique à un directeur de magasin, verra-t-il les chiffres des autres régions ?
* **Où sera ce tableau de bord demain ?** Perdu au fond d'une conversation, ou aussi dans l'application de l'équipe, pour ceux qui n'utilisent pas Claude ?

Dessiner un graphique n'est plus difficile. Répondre à ces trois questions, si.

---

## Souvent, il ne faut rien construire

Je suis consultant data, et c'est ce que je recommande le plus souvent. Si tous vos lecteurs ont déjà Claude ou ChatGPT au travail, servez-vous-en : ils créent désormais des tableaux de bord qui se recalculent à chaque ouverture. Ce sont de bons produits.

---

## Le cas où rien ne convenait

Notre premier client, un grand réseau de distribution, voulait ajouter l'IA à l'application que ses équipes ouvrent tous les jours. Chaque contrainte éliminait une solution du marché.

* **Des milliers de lecteurs, sans compte.** Directeurs de magasin, directeurs régionaux, siège : personne n'a de compte Claude. Les assistants d'IA étaient donc éliminés.
* **Des droits qui existent déjà.** Un directeur de magasin voit son magasin, pas celui du voisin. Ces règles sont dans l'application ; les recopier ailleurs, c'est risquer qu'un jour les deux copies divergent.
* **Des calculs maison.** L'entreprise calcule ses ventes à sa façon : son calendrier commercial, ses comparaisons d'une année sur l'autre. Ces règles vivent dans un programme à elle, son « moteur de calcul ». Aucun logiciel du marché ne s'en sert sans tout réécrire.
* **Pas de prix par lecteur.** À 20 € par mois et par lecteur, 3 000 lecteurs coûtent 720 000 € par an, pour des chiffres que l'entreprise possède déjà.

---

## L'idée : l'IA écrit la question, pas les chiffres

Quand une IA dessine un graphique, elle calcule souvent les chiffres elle-même, puis les recopie : une erreur passe inaperçue. Nous avons pris le chemin inverse : l'IA écrit seulement la question, et le moteur de calcul de l'entreprise y répond.

C'est BI Components : une brique logicielle gratuite et open source, que les développeurs ajoutent à une application. Avec elle, un tableau de bord s'écrit ainsi :

```html
<score-card measure="ventes" compare="year"></score-card>
<line-chart measure="ventes" time="month"></line-chart>
<bar-chart measure="ventes" by="region"></bar-chart>
```

Ce sont l'IA ou un développeur qui écrivent ces lignes, mais elles se lisent : le total des ventes comparé à l'an dernier, une courbe mois par mois, des barres par région. Aucun chiffre, seulement des noms.

À l'ouverture, chaque élément pose sa question au moteur : « les ventes, par mois », « les ventes, par région ». L'application, où chacun se connecte avec son identifiant, dit au moteur qui regarde. Le moteur calcule avec sa propre définition des ventes, et ne renvoie que ce que cette personne a le droit de voir. Le directeur de magasin voit son magasin ; la directrice commerciale voit tout.

---

## « Des dashboards en code. N'importe quel client les écrit, n'importe quel moteur y répond. »

C'est notre formule. Un dashboard est un tableau de bord. « En code » : c'est un petit texte, comme celui ci-dessus, qu'on écrit, relit, copie et range. Le « client », ici, n'est pas l'entreprise cliente mais le logiciel qui écrit ce texte : Claude ou ChatGPT dans une conversation, un développeur dans une page, l'IA intégrée à une application. De l'autre côté, n'importe quel moteur répond : celui que l'entreprise a déjà ou, si elle n'en a pas, un outil du marché qui joue ce rôle. Rien à déménager.

Pensez au langage SQL, la façon standard d'interroger une base de données : des centaines de logiciels l'écrivent, presque toutes les bases y répondent. BI Components fait la même chose pour les tableaux de bord : le langage entre votre IA et vos données. Écrit une fois — dans une conversation, dans votre code ou par votre application — un tableau de bord s'ouvre partout, sur le moteur que vous avez déjà.

Revenons à notre directrice commerciale. Son Claude est relié au moteur de l'entreprise par un connecteur, une connexion installée une fois par l'équipe informatique. Elle construit son tableau de bord dans la conversation et demande à l'enregistrer : le même texte est rangé sur le serveur de l'entreprise. Le lendemain, il s'ouvre dans l'application de l'équipe, pour les directeurs de magasin qui n'ont pas Claude, chacun avec ses chiffres.

Un mot sur la sécurité. Un texte écrit par une IA peut contenir des erreurs. Il s'affiche donc dans un cadre isolé du reste de l'application, et la seule chose qu'il puisse faire, c'est demander des chiffres. Le moteur vérifie chaque demande, avec les droits de qui la fait.

---

## La preuve, en public

[Open Data Analytics](https://opendata.unytics.io), notre site de tableaux de bord sur des données publiques, montre ce fonctionnement en public. Le 11 décembre 2026, une conversation dans Claude a produit un tableau de bord sur le prix au mètre carré à Paris, puis, à la demande de la personne, l'a proposé à la galerie du site. Après relecture par un humain, il est devenu [une page du site](https://opendata.unytics.io/artifacts/paris-prix-m2-petits-grands-2025/) : le même texte, hors de Claude.

Ce chemin fonctionne dans Claude. ChatGPT accepte le même type de connecteur, mais nous ne l'avons pas encore testé.

---

## Ce que BI Components ne fait pas

* **Ce n'est pas un logiciel de tableaux de bord complet** : ni outil pour les dessiner à la souris, ni gestion des comptes. Il se glisse dans les applications que vous avez déjà.
* **Il faut un moteur de calcul.** L'application dit qui regarde, mais c'est le moteur qui applique les droits : s'il ne le fait pas, personne ne le fait.
* **Le connecteur pour les assistants n'est pas fini.** Celui que nous fournissons en exemple ne vérifie pas encore qui l'utilise depuis Claude : l'entreprise doit l'ajouter avant de l'ouvrir à ses équipes. Notre directrice commerciale est une illustration ; chez le premier client, tout passe par l'application, qui identifie chacun.
* **C'est jeune.** Un seul client l'utilise au quotidien. Je préfère le dire.

---

## Pourquoi nous l'avons construit

Les assistants changent tous les trimestres. Il y a un an, ils dessinaient des images ; cet automne, des tableaux de bord qui se mettent à jour ; l'an prochain, autre chose.

Ce qui ne doit pas changer, c'est d'où viennent les chiffres et qui a le droit de les voir. Nous avons donc misé sur ce qui dure : le moteur de l'entreprise, ses définitions et ses droits, écrits une fois. Et des tableaux de bord en petit texte, rangés chez elle, qui s'ouvrent dans Claude aujourd'hui, dans l'application demain, et dans ce qui viendra ensuite.

Posez-vous la question : **si vous changiez d'assistant demain, vos tableaux de bord vous suivraient-ils ?**

---

*Vous devez mettre des chiffres fiables sous les yeux de milliers de lecteurs, avec ou sans IA ? [Parlons-en lors d'un échange data de 30 minutes](https://unytics.io/book-meeting/).*
