---
title: "Politique de confidentialité"
description: "Comment Unytics traite les données personnelles sur unytics.io, dans le playground BI Components et dans les fonctions distantes de BigFunctions : ce qui est collecté, pourquoi, où c'est conservé, par qui c'est traité et vos droits."
date: 16 décembre 2026
---

# Politique de confidentialité

Cette politique explique quelles données personnelles Unytics traite sur le site unytics.io, dans le [playground BI Components](https://unytics.io/bi-components/examples/playground/) et dans les fonctions distantes de [BigFunctions](https://unytics.io/bigfunctions/), pourquoi, et ce que vous pouvez faire. Nous la gardons courte et ne décrivons que ce que les services font réellement.

[TOC]

## Qui nous sommes {#who-we-are}

Unytics est responsable du traitement des données personnelles décrites ici. Pour toute question ou demande sur vos données, écrivez à [contact@unytics.io](mailto:contact@unytics.io).

## Le site unytics.io {#website}

Vous pouvez lire unytics.io sans compte.

- **Statistiques de visite** : nous utilisons [Plausible Analytics](https://plausible.io/data-policy), un service hébergé dans l'UE qui n'utilise aucun cookie et compte les visites et les pages vues sans vous identifier.
- **Polices** : les pages chargent leurs polices depuis Google Fonts ; votre navigateur envoie donc votre adresse IP à Google lorsqu'il les télécharge.
- **Langue** : votre choix entre anglais et français est conservé dans votre navigateur (stockage local), jamais envoyé chez nous.
- **Newsletter** : si vous vous abonnez via le formulaire de la newsletter, fourni par Twilio SendGrid, nous utilisons votre adresse email uniquement pour vous envoyer la newsletter. Chaque envoi contient un lien de désabonnement.
- **Email** : si vous nous écrivez, nous utilisons votre message uniquement pour vous répondre.

L'abonnement à la newsletter dure jusqu'à votre désabonnement.

Sur le site, seul votre choix de langue est conservé, dans le stockage local. Plausible n'utilise aucun cookie.

## Le playground BI Components {#playground}

Vous pouvez consulter les exemples, les dashboards et les conversations enregistrées du playground sans compte. Poser une question à l'assistant, envoyer un dashboard ou le programmer demande de vous connecter.

### Ce que nous recevons quand vous vous connectez {#playground-sign-in}

Vous vous connectez avec Google, GitHub ou un lien envoyé à votre adresse email, via Firebase Authentication (Google Cloud Identity Platform). Nous recevons :

- votre adresse email, et si le fournisseur l'a vérifiée ;
- votre nom d'affichage et, si le fournisseur le partage, un lien vers votre photo de profil ;
- un identifiant unique d'utilisateur, la méthode de connexion utilisée, et les dates de création du compte et de dernière connexion.

Nous ne demandons à Google et à GitHub que ce profil de base. Nous n'avons accès ni à vos emails, ni à vos fichiers, ni à vos contacts, ni à aucune autre donnée de votre compte Google ou GitHub.

### Ce que nous conservons pendant que vous l'utilisez {#playground-data}

Dans une base Google Cloud Datastore de la région europe-west1 (Belgique) :

- **Vos conversations** : les questions que vous posez à l'assistant et ses réponses, pour que vous puissiez les retrouver.
- **Vos dashboards et programmations** : les dashboards que vous enregistrez, envoyez ou programmez, et la programmation de chacun.
- **Les informations de votre compte** : votre adresse email vérifiée et votre nom, pour que les dashboards programmés puissent vous être envoyés en votre absence.
- **Vos destinations** : les adresses de webhook Slack, Microsoft Teams ou Google Chat que vous ajoutez. Chaque adresse est chiffrée (Fernet) avec une clé conservée dans Google Cloud Secret Manager, jamais stockée à côté des données ; le playground ne vous la montre que masquée.
- **Journaux d'usage, pour les quotas et la lutte contre les abus** : pour chaque question, votre compte, l'heure, le nombre d'appels au modèle et leur coût ; pour chaque envoi, votre compte, l'heure, le titre du dashboard, le nom et le type de la destination, et le résultat. Ces journaux ne contiennent jamais le texte de vos questions ni une adresse de webhook. Unytics les consulte dans une vue d'administration, pour appliquer les limites quotidiennes et maîtriser les coûts.

Comme pour tout service web, Google Cloud et Cloudflare enregistrent aussi des journaux techniques des requêtes (adresse IP, navigateur, adresse demandée, heure), utilisés pour la sécurité et le dépannage.

Nous ne lisons pas vos conversations ni vos dashboards, sauf pour corriger un problème que vous nous signalez, pour enquêter sur un abus, ou lorsque la loi l'exige.

### Pourquoi nous utilisons vos données {#playground-purposes}

- Pour vous connecter et conserver vos conversations, dashboards et destinations : c'est le service que vous demandez.
- Pour répondre à vos questions avec l'assistant : votre question et la conversation en cours sont envoyées au modèle.
- Pour envoyer vos dashboards là où vous le demandez : à votre propre adresse email ou à vos propres destinations, et nulle part ailleurs.
- Pour appliquer les quotas, prévenir les abus et sécuriser le service : notre intérêt légitime à faire fonctionner un service gratuit en toute sécurité.

Nous ne vendons pas vos données, n'affichons pas de publicité, ne faisons pas de profilage et ne vous envoyons pas d'emails marketing depuis le playground.

### Qui les traite {#playground-processors}

- **Google Cloud** : hébergement sur Cloud Run (europe-west1), la base Datastore (europe-west1), Secret Manager, Firebase Authentication, et le modèle de l'assistant, Gemini sur Vertex AI. Le modèle est appelé via le point d'accès global de Vertex AI : une question peut donc être traitée dans n'importe quelle région Google Cloud. Google n'utilise pas les requêtes et réponses de ses clients Vertex AI pour entraîner ses modèles sans leur autorisation : voir [Vertex AI et gouvernance des données](https://cloud.google.com/vertex-ai/generative-ai/docs/data-governance).
- **Twilio SendGrid** : envoie les emails que vous demandez au playground de vous envoyer, et la newsletter du site.
- **Cloudflare** : le réseau devant unytics.io (proxy et cache), par lequel passe chaque requête vers le site et le playground.
- **Plausible Analytics** : les statistiques de visite du site.

Lorsque vous ajoutez une destination Slack, Teams ou Google Chat, l'espace de travail correspondant reçoit ce que vous y envoyez, selon les conditions de ce service.

### Combien de temps nous les conservons {#playground-retention}

- Vos conversations, dashboards, programmations et destinations sont conservés jusqu'à ce que vous les supprimiez. Vous pouvez supprimer vos conversations et vos destinations et désactiver vos programmations dans le playground.
- Votre compte et tout ce qui y est rattaché sont conservés jusqu'à ce que vous nous demandiez de les supprimer : écrivez à [contact@unytics.io](mailto:contact@unytics.io) depuis l'adresse de votre compte, et nous les supprimons sous un mois.

### Ce que votre navigateur conserve {#playground-browser}

Sur le playground, Firebase conserve votre connexion dans votre navigateur (IndexedDB), pour que vous restiez connecté. Quand vous vous connectez par lien email, l'adresse saisie est conservée dans le stockage local jusqu'à l'ouverture du lien ; une action commencée avant une redirection de connexion est conservée dans le stockage de session jusqu'à votre retour. Le playground ne dépose aucun cookie publicitaire ou de suivi.

### Services d'API Google {#google-api-services}

L'utilisation par le playground des informations reçues des API Google, et leur transfert à toute autre application, respecteront la [politique relative aux données utilisateur des services d'API Google](https://developers.google.com/terms/api-services-user-data-policy), y compris les exigences d'utilisation limitée (Limited Use). Nous utilisons les informations reçues de la connexion Google (votre adresse email, votre nom et votre photo de profil) uniquement pour vous connecter et vous envoyer ce que vous demandez. Nous ne les utilisons pas à des fins publicitaires, nous ne les vendons pas, nous ne les transférons à personne sauf pour fournir le service ou lorsque la loi l'exige, et nous ne les utilisons pas pour entraîner des modèles d'intelligence artificielle ou d'apprentissage automatique.

## BigFunctions {#bigfunctions}

Cette section concerne les fonctions distantes de [BigFunctions](https://unytics.io/bigfunctions/) lorsque vous les appelez sur les datasets publics hébergés par Unytics (le projet Google Cloud `bigfunctions`).

Les fonctions SQL et JavaScript s'exécutent entièrement dans votre propre BigQuery : rien ne nous parvient, sauf que certaines fonctions SQL lisent des tables que nous hébergeons, et BigQuery enregistre ces lectures dans nos journaux d'audit. Si vous déployez BigFunctions dans votre propre projet, rien ne nous parvient.

### Ce que nous enregistrons à chaque appel {#bigfunctions-calls}

À chaque appel d'une fonction distante, nous enregistrons :

- l'adresse email de l'appelant (un utilisateur ou un compte de service) ;
- le projet Google Cloud ;
- la fonction et la région ;
- le nombre de lignes, la durée et le statut de l'appel.

Si l'appel échoue, nous enregistrons aussi le message d'erreur, qui peut contenir une partie des données d'entrée qui ont causé l'erreur.

### Vos arguments {#bigfunctions-arguments}

Les arguments que vous passez à une fonction sont traités uniquement pour calculer le résultat. Ils ne sont pas conservés, sauf ce qui peut apparaître dans un message d'erreur. Certaines fonctions envoient leurs arguments au service qu'elles appellent (par exemple Google Maps, SendGrid ou un modèle d'IA) : c'est alors la politique de ce service qui s'applique.

### Quotas {#bigfunctions-quotas}

Pour appliquer les quotas, nous conservons l'adresse email de l'appelant, la fonction, le jour et le nombre de lignes dans Google Cloud Datastore. Ces enregistrements sont supprimés automatiquement au bout de 60 jours.

### Contacts {#bigfunctions-contacts}

À partir des appels, nous tenons une liste de contacts : adresse email, projet, première et dernière utilisation, et nombre d'appels. Sur la base de notre intérêt légitime, nous l'utilisons pour envoyer :

- des messages de service sur BigFunctions ;
- aux adresses professionnelles uniquement, des présentations d'autres outils Unytics (par exemple BI Components).

Chacun de ces emails indique pourquoi vous le recevez et contient un lien de désabonnement en un clic. Vous pouvez vous y opposer à tout moment, et nous conservons votre désabonnement.

### Combien de temps nous les conservons {#bigfunctions-retention}

- **Journaux bruts** (appels, requêtes HTTP, lectures de nos tables par les fonctions SQL, messages d'erreur) : 13 mois, puis supprimés automatiquement.
- **Quotas** : 60 jours, puis supprimés automatiquement.
- **Contacts** : 3 ans après votre dernier appel, pour tout le monde. Ensuite, votre adresse email est remplacée par un identifiant aléatoire et la liste des projets est vidée, de sorte que plus rien ne permet de vous identifier.
- **Statistiques** : des comptages agrégés anonymes (appels, utilisateurs et projets par fonction et par jour) sont conservés sans limite de durée.

### Qui les traite {#bigfunctions-processors}

- **Google Cloud** : hébergement des fonctions et des données décrites ci-dessus.
- **Twilio SendGrid** : envoie les emails.
- **Les API appelées par certaines fonctions** : elles reçoivent les arguments que ces fonctions leur envoient.

Pour accéder à vos données, les rectifier, les effacer ou vous opposer à leur utilisation, écrivez à [contact@unytics.io](mailto:contact@unytics.io).

## Transferts hors de l'UE {#transfers}

Certains des prestataires ci-dessus (Google, Cloudflare, Twilio SendGrid) peuvent traiter des données hors de l'Union européenne, notamment aux États-Unis. Ces transferts reposent sur le Data Privacy Framework UE-États-Unis lorsque le prestataire y est certifié, ou sur les clauses contractuelles types de la Commission européenne incluses dans ses conditions de traitement des données.

## Vos droits {#your-rights}

En vertu du RGPD, vous pouvez demander à accéder à vos données, à les rectifier, à les effacer, à les recevoir dans un format portable, à en limiter l'utilisation ou à vous y opposer. Écrivez à [contact@unytics.io](mailto:contact@unytics.io). Si vous estimez que vos droits n'ont pas été respectés, vous pouvez déposer une plainte auprès de la CNIL : [cnil.fr](https://www.cnil.fr/fr/plaintes).

## Modifications {#changes}

Si cette politique change, nous publions la nouvelle version sur cette page avec sa nouvelle date d'entrée en vigueur.
