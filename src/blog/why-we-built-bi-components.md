---
title: "Charts Are Everywhere in AI Assistants Now. Why We Still Built BI Components"
description: "Asking Claude for a chart takes ten seconds. Knowing where the figures come from, who may see them and where to find that dashboard tomorrow is another matter. The case where nothing fit, and why we built BI Components."
date: 2026-12-11
---

# Charts Are Everywhere in AI Assistants Now. Why We Still Built BI Components

Monday morning, a sales director opens Claude, her company's AI assistant, and types: "Show me our sales this quarter, by region." Ten seconds later, a chart appears, with a sentence: "The South-West is down 8%."

It works. It is even impressive. Then come the questions.

* **Where does this −8% come from?** From the definition of sales that finance uses, or from a calculation the AI improvised?
* **Who may see it?** If she forwards this chart to a store manager, will he see the figures of the other regions?
* **Where will this dashboard be tomorrow?** Lost at the bottom of a conversation, or also in the team's app, for those who don't use Claude?

Drawing a chart is no longer hard. Answering these three questions is.

---

## Often, build nothing

I am a data consultant, and this is what I recommend most often. If all your readers already have Claude or ChatGPT at work, use them: they now build dashboards that recompute their figures each time they are opened. These are good products.

---

## The case where nothing fit

Our first client, a large retail network, wanted to add AI to the app its teams open every day. Each constraint ruled out a product on the market.

* **Thousands of readers, with no account.** Store managers, regional managers, headquarters: nobody has a Claude account. So AI assistants were out.
* **Rights that already exist.** A store manager sees their store, not the one next door. These rules live in the app; copying them elsewhere risks the two copies drifting apart one day.
* **Home-made calculations.** The company computes its sales its own way: its retail calendar, its year-on-year comparisons. These rules live in a program of its own, its "calculation engine". No product on the market uses it without rewriting everything.
* **No price per reader.** At €20 per reader per month, 3,000 readers cost €720,000 a year, for figures the company already owns.

---

## The idea: the AI writes the question, not the figures

When an AI draws a chart, it often computes the figures itself, then copies them in: a mistake goes unnoticed. We took the opposite path: the AI only writes the question, and the company's calculation engine answers it.

That is BI Components: a free, open-source software building block that developers add to an app. With it, a dashboard is written like this:

```html
<score-card measure="sales" compare="year"></score-card>
<line-chart measure="sales" time="month"></line-chart>
<bar-chart measure="sales" by="region"></bar-chart>
```

The AI or a developer writes these lines, but anyone can read them: total sales compared with last year, a line month by month, bars by region. No figures, only names.

When the page opens, each element asks the engine its question: "sales, by month", "sales, by region". The app, where everyone signs in, tells the engine who is looking. The engine computes with its own definition of sales, and returns only what that person may see. The store manager sees their store; the sales director sees everything.

---

## "Dashboards as code. Any client writes them, any engine answers them."

That is our formula. "As code": a dashboard is a short text, like the one above, that you write, review, copy and store. The "client" here is not the client company but the software that writes this text: Claude or ChatGPT in a conversation, a developer in a page, the AI built into an app. On the other side, any engine answers: the one the company already has or, if it has none, a product on the market that plays that role. Nothing to move.

Think of SQL, the standard way to query a database: hundreds of tools write it, almost every database answers it. BI Components does the same for dashboards: the dashboard language between your AI and your data. Write a dashboard once — in a conversation, in your code or from your app — and open it anywhere, on the engine you have.

Back to our sales director. Her Claude is linked to the company's engine by a connector, a connection the IT team installs once. She builds her dashboard in the conversation and asks to save it: the same text is stored on the company's server. The next day, it opens in the team's app, for the store managers who don't have Claude, each with their own figures.

A word on security. A text written by an AI can contain mistakes. So it is shown in a frame isolated from the rest of the app, and the only thing it can do is ask for figures. The engine checks every request, with the rights of whoever makes it.

---

## The public proof

[Open Data Analytics](https://opendata.unytics.io), our site of dashboards on public data, shows this in public. On 11 December 2026, a conversation in Claude produced a dashboard on the price per square metre in Paris, then, at the person's request, proposed it to the site's gallery. After review by a human, it became [a page of the site](https://opendata.unytics.io/artifacts/paris-prix-m2-petits-grands-2025/): the same text, outside Claude.

This path works in Claude. ChatGPT accepts the same kind of connector, but we have not tested it yet.

---

## What BI Components does not do

* **It is not a complete dashboard product**: no tool to draw dashboards with the mouse, no account management. It slots into the apps you already have.
* **You need a calculation engine.** The app says who is looking, but the engine applies the rights: if it does not, nobody does.
* **The connector for assistants is not finished.** The one we provide as an example does not yet check who uses it from Claude: a company must add that before opening it to its teams. Our sales director is an illustration; at the first client, everything goes through the app, which identifies everyone.
* **It is young.** One client uses it every day. I would rather say it.

---

## Why we built it

Assistants change every quarter. A year ago, they drew pictures; this autumn, dashboards that update themselves; next year, something else.

What should not change is where the figures come from and who may see them. So we bet on what lasts: the company's engine, its definitions and its rights, written once. And dashboards as short texts, kept by the company, that open in Claude today, in the app tomorrow, and in whatever comes next.

Ask yourself: **if you changed assistants tomorrow, would your dashboards come with you?**

---

*You need figures people can trust in front of thousands of readers, with or without AI? [Let's talk about it in a 30-minute data chat](https://unytics.io/book-meeting/).*
