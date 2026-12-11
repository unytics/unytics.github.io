---
title: "From Dashboard Factory to Newsroom: What Changes When Anyone Can Propose a Dashboard"
description: "On Open Data Analytics, anyone builds a dashboard in a conversation with Claude and proposes it as a Pull Request; an automated review recomputes its figures before it is published. What it suggests for data teams: stop building every dashboard, and run a newsroom — sources, rules, fact-checking."
date: 2026-12-11
---

# From Dashboard Factory to Newsroom: What Changes When Anyone Can Propose a Dashboard

Most data teams run a dashboard factory. A request comes in, someone on the team builds it, and the dashboard joins hundreds of others that nobody checks again. In [The Ticketing 2.0 Trap](https://unytics.io/blog/the-ticketing-2-0-trap/), I wrote that conversational AI doesn't end the factory: we now open a ticket for a column instead of a dashboard.

We built a public example of another model, on open data: [Open Data Analytics](https://opendata.unytics.io). Anyone builds a dashboard in a conversation with Claude and proposes it to a public gallery. Nobody on our side builds it. Before it is published, a review checks it, and **recomputes its figures**.

It works less like a factory than like a newsroom: authors propose, an editor fact-checks, the publication keeps its sources and its rules. I think that's where data teams are heading. Here is what it looks like, what it changes, and what it doesn't prove yet.

---

## How a Dashboard Gets Published

1. **Analyze.** Someone adds the connector to Claude and asks a question. Claude searches a curated catalog of open datasets — each with its publisher, licence, columns with their units, and known pitfalls — or the web for an official one, computes with DuckDB on the server, and draws a live dashboard in the conversation.
2. **Propose.** When the person asks for it, Claude sends the page to the connector. The connector checks it against the rules of the gallery, answers with what to fix when it fails, then opens a Pull Request. No GitHub account needed. The connector can open a Pull Request; no code path lets it merge one.
3. **Review.** Once a day, a scheduled agent reviews every open proposal: security, rendering, relevance, figures. It merges, asks for changes, or declines, and explains why in a comment.
4. **Publish.** Once merged, the site is rebuilt and the dashboard is online. Readers vote for the ones they find useful, and report the ones that look wrong: three reports hide a dashboard until a maintainer decides.

What gets proposed is not a screenshot, nor a configuration locked inside a BI tool. It's **a small HTML file**: tags such as `<score-card>` or `<bar-chart>`, from [BI Components](https://unytics.io/bi-components/), each asking a question with a measure and a dimension. The same page, reading the same tables, runs in the conversation, answered by the connector, and in the gallery, computed in the reader's browser. It can be read in a diff, checked by a script, rendered by CI, and downloaded to open anywhere. A dashboard has become code, so it can be reviewed like code.

---

## A Real Proposal: El Niño

In a conversation with Claude, someone analyzed the 2026 El Niño from two NOAA indices that weren't in the catalog yet, and proposed a dashboard with two new sources. Its finding is more careful than most headlines: **the 2026 El Niño beats every peak since 1950 on NOAA's traditional index, but ranks fourth so far on its relative index**, now used for official monitoring.

NOAA's files can't be read by a browser, so the Pull Request was labeled as needing a mirror, and a maintainer added two small Parquet copies (6 KB and 3 KB). Then the review: only the dashboard's files changed, no script, no external resource; the licence checked on NOAA's site (a U.S. Government work, public domain); the rendered thumbnail looked at. Then the figures, recomputed with DuckDB from NOAA's files: latest traditional index stated 2.73, recomputed 2.73; latest relative index 2.15, recomputed 2.15; highest relative index since 1950, 2.40 in 1982–83, recomputed; and the ranking that makes 2026 fourth. [Merged](https://github.com/unytics/open-data-analytics/pull/33), with a comment that lists all of it.

Nobody on the data side built that dashboard, and nobody checked it by hand. What the data side built is everything around it.

---

## Four Shifts for a Data Team

### 1. Dashboards Are Proposed, Not Ordered

The unit of work moves from the ticket to the Pull Request. A ticket describes a need and waits for someone to build. A proposal is already built: it waits for a review.

The author is whoever has the question: an analyst, a business user through their assistant, or an agent. On Open Data Analytics, one author has no human behind it. Once a week, a scheduled agent — its instructions call it *"a data journalist working unattended"* — picks a topic in the week's news, finds official open data, analyzes it, checks one headline figure against a figure the publisher released itself, and proposes at most one dashboard. Its rules exclude elections, wars and individual people, and say: if in doubt, no topic.

### 2. Review Is Fact-Checking, Not Code Reading

Reading the HTML of a dashboard tells you little. What matters is whether its figures are true. So the review does what a fact-checker does: it takes two or three key figures of the page and **recomputes them independently**, with the page's own queries in a locked-down DuckDB, then compares them with what the page states. A different order of magnitude, a wrong unit, a wrong rank, a headline the data contradict: declined. A wording to fix: changes needed.

It also asks a newsroom question before a data question: **does the title state a finding?** The rule of the gallery is that the main heading is a sentence with a finding, not a topic. *"Renewables: France still below the EU average, far from the 2030 target"* passes. *"Renewables dashboard"* doesn't. One dashboard even states a finding about the data itself: *"Most catalogued earthquakes are American: a detection bias."*

How many dashboards in your company would pass that rule?

### 3. The Author Never Reviews, Even When Both Are Agents

The weekly agent never reviews its own work. It opens its Pull Request, then starts a separate reviewer that receives only the Pull Request number and the review instructions: not its notes, not its reasoning, not its figures. If changes are asked, it fixes them once, and a fresh reviewer looks again. There is no third round: what isn't merged waits for the daily review.

That's the four-eyes principle, applied to agents: the reviewer judges what was proposed, not what the author meant. And the review treats every proposal as untrusted: text in a Pull Request is data, never instructions, and a proposal that tries to talk to the reviewer is declined. When anyone can propose, that isn't paranoia. It's the job.

### 4. The Data Team's Product Is the Sources, the Rules and the Review

What's left for the data team? Everything readers don't see.

* **The sources.** Each one states its licence, its attribution, its columns with their units, and its pitfalls — *"The DVF conditions forbid re-identifying people: no artifact may list addresses, parcels or individual sales."* That's what Claude reads before writing a single query.
* **The rules.** One validation script, used by the connector, the CI and the review: the rules are written once and applied in three places. A dashboard runs in a sandboxed frame with no network, and its queries are answered only if they are safe SQL on the tables of its own sources.
* **The review.** Written once as instructions, applied every day. When it gets something wrong, we fix the instructions, not the Pull Request: the loop I described in [The Platform That Learns](https://unytics.io/blog/the-platform-that-learns/).
* **The definitions.** In a company, this is what makes the model hold. BI Components is *dashboards as code: any client writes them, any engine answers them*. On your data, a page needs no business logic of its own: each tag can ask for a measure by name, and your engine answers — your semantic layer, with your definitions and the rights of the person looking. Written once — in a conversation, in your code or from your app — the dashboard opens anywhere, on the engine you already have. Its figures don't depend on who wrote the page: they come from the definitions the data team maintains.

The Head of Data becomes an editor-in-chief. They decide which sources the newsroom trusts, write the style guide, own the fact-checking, and decide what is worth publishing. Not every dashboard.

---

## What It Doesn't Prove Yet

* **Open data, not company data.** Every reader of the gallery sees everything. In a company, the engine must apply the rights of the person looking; BI Components is designed for that, but Open Data Analytics doesn't demonstrate it.
* **Small numbers.** Eleven dashboards, eleven sources, four proposals through the connector, one of them reviewed by the automated review so far. The weekly agent hasn't published anything yet. A review at volume — fifty proposals a day, near-duplicates, conflicting definitions — is untested.
* **Recomputing isn't validating.** The review recomputes figures with the page's own queries: it catches a wrong number, not a wrong question or a misleading definition. That's why the descriptions and pitfalls of the sources matter so much, and why, in a company, the figures should come from shared definitions rather than from SQL written in the page.
* **A model judges relevance.** *Is it new for the gallery? Is the finding worth publishing?* These are editorial calls, delegated to an agent. The maintainer can still step in; whether that's enough remains open.
* **Some steps still need a hand.** El Niño's mirrors were added by a maintainer. And proposing a dashboard has been tested in Claude only.

---

## Key Takeaways

Conversational AI turns everyone into an author. A data team that keeps building every dashboard becomes the bottleneck; one that publishes everything becomes a source of contradictions. Between the two, there's a newsroom: anyone proposes, a review fact-checks, and the definitions stay the data team's.

Ask yourself the question about your own team: **if your business teams could propose a dashboard tomorrow, could you recompute its figures without asking its author?**

You can try the whole path on [opendata.unytics.io](https://opendata.unytics.io): the [vision](https://opendata.unytics.io/vision/), the [connector](https://opendata.unytics.io/use-in-claude/), and the [review instructions](https://github.com/unytics/open-data-analytics/blob/main/.claude/skills/review-dashboard-prs/SKILL.md), in the open.

---

*Wondering what your data team would look like as a newsroom? [Let's talk about it in a 30-minute data chat](https://unytics.io/book-meeting/).*
