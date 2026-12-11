---
title: "Charts Are Everywhere in AI Assistants Now. Why We Still Built BI Components"
description: "Claude, ChatGPT and the BI vendors now draw live dashboards in a conversation. Most teams should build nothing. Here is the case where nothing fit, and why our answer became dashboards as code: any client writes them, any engine answers them."
date: 2026-12-11
---

# Charts Are Everywhere in AI Assistants Now. Why We Still Built BI Components

Ask an AI assistant for a chart of your sales. A year ago, you got a picture. Today, you get a live dashboard.

[Claude Data](https://claude.com/changelog/claude-data-generally-available) has been generally available since 10 November 2026: each chart carries its query, and runs it again when you open it. ChatGPT's [data agent](https://openai.com/index/put-data-to-work/) builds refreshable dashboards on your warehouse. And since [MCP Apps](https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/) became part of the protocol in January, Metabase, Hex, Databricks and others show their own charts inside the conversation.

Drawing the chart is no longer the hard part. Three questions are:

* **Where do the figures come from?** Your definitions, or SQL the model just wrote?
* **Whose rights answer?** The person looking, the person who shared, or a service account?
* **Where does the dashboard live?** Only in the assistant, for people with an account there? Or also in your own app?

---

## Most of the time, build nothing

I say it first, because it is what I advise in my missions.

* **Your readers already have Claude or ChatGPT at work?** Use Claude Data or ChatGPT's data agent. Invest in certified queries and in a semantic layer (dbt, Cube, Looker).
* **All your data is on one platform?** Use its agent and its embedding: Looker, Databricks, Snowflake, Power BI.
* **You have a BI tool your readers like?** Plug in its MCP server. Readers keep their rights, the assistant gets your dashboards.
* **An analyst explores a file, once?** Let the model draw the chart. That is fine.

---

## The case where nothing fit

The first client is a large retail network. The need sounded simple: add a conversational interface to the app its teams use every day. Each constraint ruled out a family of products.

* **Thousands of readers, with no account.** Store managers, regional managers, headquarters. No account on the warehouse, on a BI tool, or on an assistant. Everything that lives in the assistant was out.
* **Rights carried by the app.** A store manager sees their store, a regional manager their region. These rights already exist, in the session of the app. Copying them into a vendor's user attributes makes a second source of truth.
* **The company's own metrics engine.** A retail calendar, comparable stores, some queries on Snowflake, others on DuckDB. No platform takes that without a migration.
* **No price per seat.** With a modest assumption, 3,000 readers at €20 a month, that is €720,000 a year to show figures the company already owns.

So we built the missing piece: HTML tags that ask questions, answered by the company's engine. The model writes the tags. The engine writes the figures.

---

## Then the assistants caught up

Once dashboards in Claude became ordinary, the next question was obvious. Could someone build a dashboard in a conversation, and find it in the app the next day? And could the app keep working for readers with no assistant account?

The easy answer is a second stack: dashboards rebuilt for each assistant, the definitions and the rights written twice. That is exactly the divergence we had avoided. So we kept the tags as the common language, and left the engine where it was.

---

## Dashboards as code. Any client writes them, any engine answers them.

That is what [BI Components](https://unytics.io/bi-components/) is today: the dashboard language between your AI and your data. Write a dashboard once — in a conversation, in your code or from your app — and open it anywhere, on the engine you have.

**A dashboard is a few HTML tags.**

```html
<score-card measure="revenue" compare="year"></score-card>
<bar-chart measure="revenue" by="region"></bar-chart>
```

No SQL, no figures: names. It works like SQL: any tool writes it, any database answers it. Claude or ChatGPT write the tags in a conversation. A developer writes them in a page. The app can generate them.

**Any engine answers them.** Supabase, Cube, MetricFlow or the dbt Semantic Layer behind a small Python host, DuckDB in the browser on a file, or your own engine through a [documented contract](https://unytics.io/bi-components/reference/query-contract/). Your definitions, your comparable periods, the rights of the person looking. Nothing to migrate.

**Our app has no MCP client.** Its pages call an HTTP API; the assistants reach the same engine through an MCP server. That is a choice: MCP is the door for the assistants, not for the app.

**A dashboard built in a conversation leaves it.** Ask Claude for a live dashboard: it writes an artifact of tags that asks your server for its figures. Ask to save it: the same HTML is kept in your platform. It becomes a page of your app, for anyone your app signs in.

What a model writes runs in a sealed frame, with no network. It can only ask for figures, and your engine checks every query. The browser is a first line; [the boundary is your engine](https://unytics.io/bi-components/guides/security/).

---

## The public proof

[Open Data Analytics](https://opendata.unytics.io) runs this path in public, on open data. On 11 December 2026, in Claude, its connector answered the queries, Claude wrote a live BI Components artifact, then proposed it to the gallery. The pull request was reviewed and merged. The dashboard is now [a public page](https://opendata.unytics.io/artifacts/paris-prix-m2-petits-grands-2025/): the same HTML, outside Claude.

That was tested in Claude. ChatGPT supports the same standard, but we have not tested it yet.

---

## What it does not do

* **It is not a BI tool.** No editor, no scheduling, no user accounts. It puts dashboards in the apps you already have.
* **You need an engine.** Your semantic layer, dbt, Cube, or at least a file of measures. And your engine enforces the rights: if it does not, nothing does.
* **The example server is an example.** It has no authentication on the MCP side yet. That is the next piece of work.
* **It is young.** One user in production. I would rather say it.
* **If all your readers have Claude, Claude Data does better**, with nothing to install. The [comparisons](https://unytics.io/bi-components/compare/) say when to choose something else.

---

## Why we chose this

Assistants change every quarter. Last year, a picture. This autumn, a live dashboard. Next year, something else. The client your readers use will keep changing.

What should not change is where the figures come from, and who may see them. So we put the value where it lasts: in the engine the company already has, its definitions and its rights, written once. And in dashboards that are plain code, kept by the company, that open in Claude today, in the app tomorrow, and in whatever comes next.

Ask yourself the question for your own setup: **if you changed assistants tomorrow, would your dashboards and their definitions come with you?**

---

*You need figures people can trust in front of thousands of readers, with or without AI? [Let's talk about it in a 30-minute data chat](https://unytics.io/book-meeting/).*
