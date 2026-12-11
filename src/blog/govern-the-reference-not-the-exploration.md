---
title: "Everyone Has Their Own Numbers in Claude: Govern the Reference, Not the Exploration"
description: "Business teams now explore data in Claude, and data teams fear the chaos: no governance, different figures in every conversation. Forbidding Claude or adding another BI tool won't fix it. Two answers will: shared definitions behind the assistant, and a way to promote a dashboard to the reference, reviewed like a pull request. Open Data Analytics runs that loop in public."
date: 2026-12-11
---

# Everyone Has Their Own Numbers in Claude: Govern the Reference, Not the Exploration

More and more business people open Claude when they have a question about their data. They upload an export, plug in a connector, ask for a chart, and get a dashboard in two minutes. It's fast, it's useful, and it makes data teams uneasy.

Because the next meeting looks like this: three people, three conversations, three numbers for the same revenue. One filtered out returns, one didn't, one took the fiscal year. Nobody can say which is right, and nobody knows where the figures came from. For a Head of Data, it feels like losing control of what we spent years building: one version of the truth.

The usual reflexes are to forbid Claude, or to add yet another BI tool and ask people to go back to it. Neither works. People don't give up a tool that answers in two minutes, and a second tool just adds a second place where numbers diverge.

I think there is a third way: **keep one tool for exploration, and add a governance layer behind it.** Exploration stays free and local. The reference stays governed. That layer has two parts.

---

## 1. Behind the Assistant: Definitions It Can't Get Wrong

The figures diverge because each conversation recomputes them its own way. The first answer is not to control the conversation, but what it reads.

When the assistant reads a shared context — the definitions of your measures, the dimensions you expose, the rights of the person asking — it no longer has to guess what "revenue" means. It asks for `revenue`, and your engine answers with *its* definition, filtered to what that person may see. Three conversations, one number.

That's the idea behind [BI Components](https://unytics.io/bi-components/): *dashboards as code — any client writes them, any engine answers them.* A dashboard is a few HTML tags, each asking a question: `<score-card measure="revenue" compare="year">`. Claude writes them in a conversation, your developers in your code, your app can generate them; your semantic layer answers. Written once, the dashboard opens anywhere, on the engine you already have.

Exploration keeps its freedom. A tag can also ask a question nobody planned, in plain SQL on the tables you expose, checked against a list of safe functions. And when a page writes its own view — a join, a filter, a computed column — the answers computed from it are marked as not certified, with an "Exploratory" badge on the chart: the reader sees the difference between a measure the data team stands behind and a calculation someone just tried.

---

## 2. After the Exploration: Promoting a Dashboard to the Reference

Shared definitions settle the figures. They don't settle the dashboards: dozens of them, in dozens of conversations, some excellent, most disposable. Which ones does the company keep?

The second answer comes from software: **promotion by contribution request.** After exploring in Claude, anyone can propose to promote their dashboard to a central registry of reference dashboards. The proposal is a pull request: a small file, readable in a diff, reviewed before it becomes a reference.

The review has two layers:

* **A machine first.** It checks the rules — security, sources, rendering — and recomputes the key figures of the dashboard independently, to compare them with what the page states.
* **Then the central team.** It answers the questions no machine settles: is this the right question? Does the company need this dashboard, or does it duplicate one? Is it worth being *the* reference?

And the loop goes on. Anyone can take a reference dashboard into their own Claude, adapt it, and propose a new version. The reference evolves through contributions, not through tickets.

---

## The Public Example: Open Data Analytics

We built this loop in public, on open data: [Open Data Analytics](https://opendata.unytics.io). Here is what exists today.

1. **Explore.** Add the connector to Claude and ask a question. Claude searches a curated catalog of open datasets — each with its publisher, licence, columns with their units, and known pitfalls — computes with DuckDB on the server, and draws a live BI Components dashboard in the conversation.
2. **Propose.** When the person asks, Claude sends the page to the connector. It checks the page against the rules of the gallery, answers with what to fix when it fails, then opens a pull request. No GitHub account needed. The connector can open a pull request; no code path lets it merge one.
3. **Review.** Once a day, an agent reviews every open proposal: scope, scripts, personal data, licence, rendering, relevance, and two or three key figures recomputed with DuckDB. It merges, asks for changes, or declines, and explains why in a comment. The maintainer can still step in.
4. **Reference.** Once merged, the dashboard joins the [gallery](https://opendata.unytics.io). Readers vote, and report what looks wrong: three reports hide a dashboard until a maintainer decides.

A real case. In a conversation, someone analyzed the 2026 El Niño from two NOAA indices that weren't in the catalog yet, and proposed a dashboard with a careful finding: **a record since 1950 on NOAA's traditional index, but only fourth so far on its relative index**, now used for official monitoring. A maintainer added two small mirrors of NOAA's files, then the review recomputed the figures — latest traditional index stated 2.73, recomputed 2.73; latest relative index 2.15, recomputed 2.15; the ranking that makes 2026 fourth — and [merged it](https://github.com/unytics/open-data-analytics/pull/33).

And the iteration loop? Half of it exists. **Proposing a new version of a gallery dashboard works today**: the connector takes the id of an existing dashboard and opens an "Update" pull request, and the review checks that the new version keeps or improves the live one. **Taking a reference dashboard into Claude is the next step**: the catalog tells Claude which gallery dashboards use a source, and every dashboard can be downloaded as an HTML file, but no tool of the connector hands a dashboard to Claude to iterate on yet.

---

## What Changes for the Data Team

The data team no longer tries to control every conversation. It owns three things:

* **The definitions** that the assistant reads: measures, dimensions, rights. That's where "one version of the truth" now lives — not in a BI tool, but behind every client.
* **The rules and the review** of promotions: written once, applied by a machine every day, with the team's judgement on top. When the review gets something wrong, fix its instructions, not the pull request: the loop I described in [The Platform That Learns](https://unytics.io/blog/the-platform-that-learns/).
* **The registry** of reference dashboards: what the company agrees to look at together.

And exploration feeds the reference. A question that keeps coming back in conversations is a candidate for a dashboard; an exploratory calculation that keeps being useful is a candidate for a certified measure. As the BI Components guide puts it: *when a view keeps being useful, make it a measure.*

---

## What It Doesn't Prove Yet

* **No certified measures on Open Data Analytics.** Its sources are curated — licence, units, pitfalls — but each dashboard writes its own SQL on the tables, within a list of safe functions. Certified measures are the part of the model that the public example doesn't show; on your data, they come from your engine.
* **Open data, no rights.** Every reader of the gallery sees everything. In a company, the engine must apply the rights of the person looking; BI Components is designed for that, but the gallery doesn't demonstrate it.
* **Recomputing isn't validating.** The review recomputes figures with the page's own queries: it catches a wrong number, not a wrong question or a misleading definition. That's exactly why the definitions must live behind the assistant.
* **A model judges relevance.** On the gallery, the merge is automatic and the maintainer steps in by exception. In a company, I would keep a human approval of the central team on every reference.
* **Small numbers.** Eleven dashboards, eleven sources, four proposals through the connector, one reviewed by the automated review so far; no update proposed yet. The loop works; its behavior at volume is untested. And proposing has been tested in Claude only.

---

## Key Takeaways

Your business teams will explore data in Claude, whether you like it or not. Forbidding it pushes them to exports; adding another tool adds another truth. Keep one tool for exploration, and govern two things: the definitions the assistant reads, and the way a dashboard becomes a reference.

Ask yourself the question about your own company: **when someone builds a great dashboard in Claude tomorrow, how does it become the company's reference — and who checks its figures?**

You can try the whole loop on [opendata.unytics.io](https://opendata.unytics.io): the [connector](https://opendata.unytics.io/use-in-claude/), the [vision](https://opendata.unytics.io/vision/) and the [review instructions](https://github.com/unytics/open-data-analytics/blob/main/.claude/skills/review-dashboard-prs/SKILL.md), in the open.

---

*Your business teams are already in Claude, and you're wondering how to keep one version of the truth? [Let's talk about it in a 30-minute data chat](https://unytics.io/book-meeting/).*
