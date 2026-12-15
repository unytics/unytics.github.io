---
title: "Privacy policy"
description: "How Unytics handles personal data on unytics.io and in the BI Components playground: what is collected, why, where it is kept, who processes it and your rights."
date: 15 December 2026
---

# Privacy policy

This policy explains what personal data Unytics handles on the website unytics.io and in the [BI Components playground](https://unytics.io/bi-components/examples/playground/), why, and what you can do about it. We keep it short and only describe what the services actually do.

## Who we are

Unytics is the controller of the personal data described here. For any question or request about your data, write to [contact@unytics.io](mailto:contact@unytics.io).

## The website

You can read unytics.io without an account.

- **Visit statistics**: we use [Plausible Analytics](https://plausible.io/data-policy), a service hosted in the EU that uses no cookies and counts visits and pages viewed without identifying you.
- **Fonts**: the pages load their fonts from Google Fonts, so your browser sends your IP address to Google when it downloads them.
- **Language**: your choice of English or French is kept in your browser (local storage), never sent to us.
- **Newsletter**: if you subscribe through the newsletter form, provided by Twilio SendGrid, we use your email address only to send you the newsletter. Every newsletter has an unsubscribe link.
- **Email**: if you write to us, we use your message only to answer you.

## The BI Components playground

You can look at the examples, dashboards and recorded conversations of the playground without an account. Asking the assistant a question, sending a dashboard and scheduling one need you to sign in.

### What we collect when you sign in

You sign in with Google, GitHub or a link sent to your email address, through Firebase Authentication (Google Cloud Identity Platform). We receive:

- your email address, and whether the provider has verified it;
- your display name and, if the provider shares one, a link to your profile picture;
- a unique user identifier, the sign-in method you used, and the dates of your account creation and last sign-in.

We ask Google and GitHub only for this basic profile. We get no access to your emails, files, contacts or any other data of your Google or GitHub account.

### What we keep while you use it

Stored in a Google Cloud Datastore database in the europe-west1 region (Belgium):

- **Your conversations**: the questions you ask the assistant and its answers, so that you can find them again.
- **Your dashboards and schedules**: the dashboards you save, send or schedule, and the schedule of each.
- **Your account details**: your verified email address and your name, so that scheduled dashboards can be sent to you while you are away.
- **Your destinations**: the Slack, Microsoft Teams or Google Chat webhook addresses you add. Each address is encrypted (Fernet) with a key kept in Google Cloud Secret Manager, never stored next to the data; the playground only ever shows it to you masked.
- **Usage logs, for quotas and abuse limits**: for each question, your account, the time, the number of calls to the model and their cost; for each send, your account, the time, the dashboard title, the destination name and type, and whether it worked. These logs never hold the text of your questions nor a webhook address. Unytics sees them in an admin view, to apply daily limits and keep costs under control.

Like any web service, Google Cloud and Cloudflare also record technical logs of requests (IP address, browser, address requested, time), used for security and troubleshooting.

We do not read your conversations or dashboards, except to fix a problem you report to us, to investigate abuse, or when the law requires it.

## Why we use your data

- To sign you in and keep your conversations, dashboards and destinations: this is the service you ask for.
- To answer your questions with the assistant: your question and the conversation so far are sent to the model.
- To send your dashboards where you ask: to your own email address or to your own destinations, and nowhere else.
- To apply quotas, prevent abuse and keep the service secure: our legitimate interest in running a free service safely.

We do not sell your data, show ads, build profiles of you, or send you marketing emails from the playground.

## Who processes it

- **Google Cloud**: hosting on Cloud Run (europe-west1), the Datastore database (europe-west1), Secret Manager, Firebase Authentication, and the assistant's model, Gemini on Vertex AI. The model is called through Vertex AI's global endpoint, so a question may be processed in any Google Cloud region. Google does not use Vertex AI customer prompts and answers to train its models without the customer's permission: see [Vertex AI and data governance](https://cloud.google.com/vertex-ai/generative-ai/docs/data-governance).
- **Twilio SendGrid**: sends the emails you ask the playground to send you, and the newsletter of the website.
- **Cloudflare**: the network in front of unytics.io (proxy and cache), through which every request to the site and the playground passes.
- **Plausible Analytics**: the website's visit statistics.

When you add a Slack, Teams or Google Chat destination, the workspace behind it receives what you send to it, under that service's own terms.

## How long we keep it

- Your conversations, dashboards, schedules and destinations stay until you delete them. You can delete your conversations and destinations and turn your schedules off in the playground.
- Your account and everything attached to it stay until you ask us to delete them: write to [contact@unytics.io](mailto:contact@unytics.io) from the address of your account, and we delete them within one month.
- Newsletter subscriptions last until you unsubscribe.

## What your browser keeps

On the playground, Firebase keeps your sign-in in your browser (IndexedDB), so that you stay signed in. When you sign in with an email link, the address you typed is kept in local storage until you open the link; an action started before a sign-in redirect is kept in session storage until you come back. The playground sets no advertising or tracking cookies.

On the website, only your language choice is kept, in local storage. Plausible uses no cookies.

## Transfers outside the EU

Some of the providers above (Google, Cloudflare, Twilio SendGrid) may process data outside the European Union, notably in the United States. Those transfers rely on the EU-US Data Privacy Framework where the provider is certified under it, or on the standard contractual clauses of the European Commission included in the provider's data processing terms.

## Google API services

The playground's use and transfer to any other app of information received from Google APIs will adhere to the [Google API Services User Data Policy](https://developers.google.com/terms/api-services-user-data-policy), including the Limited Use requirements. We use the information we receive from Google sign-in (your email address, name and profile picture) only to sign you in and to send you what you ask for. We do not use it for advertising, we do not sell it, we do not transfer it to others except to provide the service or when the law requires it, and we do not use it to train artificial intelligence or machine learning models.

## Your rights

Under the GDPR, you can ask to access your data, correct it, delete it, receive it in a portable format, restrict its use or object to it. Write to [contact@unytics.io](mailto:contact@unytics.io). If you think we did not respect your rights, you can file a complaint with the CNIL, the French data protection authority: [cnil.fr](https://www.cnil.fr/fr/plaintes).

## Changes

If this policy changes, we publish the new version on this page with its new effective date.
