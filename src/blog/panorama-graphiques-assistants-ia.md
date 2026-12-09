---
title: "Where Do the Numbers Come From? A Landscape of Charts in AI Assistants, and What We Had to Build"
description: "Claude, ChatGPT, Looker, Snowflake, Databricks, Metabase, MCP Apps: everyone now shows a chart in a conversation. The format no longer makes the difference; where the numbers come from does. Seven families of solutions, a decision grid, and the case none of them covered: thousands of readers without an account, inside the company's own application."
date: 2026-12-09
---

# Where Do the Numbers Come From? A Landscape of Charts in AI Assistants, and What We Had to Build

Ask your AI assistant for a chart of your sales. Within seconds, you get a nice bar chart, with a line of commentary: "South-West sales are down 8%". Now ask yourself three questions.

* **Where does that −8% come from?** From a query on your warehouse? From an export the model read, then copied into the chart's code? From a certified metric, or an improvised calculation?
* **Who was allowed to see it?** You, the author of the conversation? Or also the colleague you are about to forward it to, who has no access to the South-West?
* **Will it still be true tomorrow?** Will the chart update, while the commentary stays frozen at −8%?

A year ago, we were still wondering whether an assistant could produce anything other than an image. That question is settled: in 2026, Claude, ChatGPT, warehouses, semantic layers and BI tools all show interactive charts in the conversation. **The format has become a commodity. Where the numbers come from has not.**

This article maps what exists, checked as of December 9, 2026: seven families of solutions, what they do with data and permissions, and the trends taking shape. I then give my decision grid — in most cases, you shouldn't build anything. Then I tell the story of the case where we did have to build something, and what it became: [BI Components](https://unytics.io/bi-components/), an open-source library.

---

## The Five Questions to Ask Any Solution

Before comparing demos, I always ask the same five questions. They, not how pretty the charts are, are what separate the solutions.

1. **Does the model see the data?** If it does, it can comment on it — but the data goes to the model provider, and the model can copy it wrong.
2. **Who enforces row-level permissions?** The warehouse, with the identity of the person who asked the question? The person who shared the dashboard? A service account? Or the person looking at it?
3. **Live or frozen?** Does the chart rerun its query every time it is opened, or does it show a snapshot taken at the time of the answer?
4. **Certified or improvised?** Does the number come from an approved definition — a metric, a certified query — or from SQL the model just wrote?
5. **Where can it be shown?** Only in the assistant, for people who have an account there? Or in your own application, for thousands of readers who have no account anywhere else?

---

## Seven Families of Solutions

### Family A — The Computed Chart: An Image or a File

This is the ancestor. The model writes Python, runs it in a sandbox, sees every row it loaded, and returns an image or a file. That's Claude's code execution, ChatGPT's data analysis.

It's perfect for an analyst exploring a file. It is **frozen** as soon as it is returned, the permissions are those of whoever loaded the data, and nothing is certified. This mode is becoming the draft mode of all the others.

### Family B — The Spec With the Data Inside

The model (or the platform's agent) writes SQL, runs it, then returns a chart specification that **contains the rows**. Looker and BigQuery's Conversational Analytics API returns a chart in Vega-Lite this way; [Snowflake CoWork](https://docs.snowflake.com/user-guide/snowflake-cortex/snowflake-intelligence) (formerly Snowflake Intelligence) draws "most Vega-Lite chart types" on semantic views, and shares a conversation "as a snapshot". Generative UI catalogs like json-render, or a Vercel AI SDK component, work the same way: the values travel in the component's props. A2UI, Google's generative UI standard, which reached 1.0 on November 11, goes one step further: it binds data on the server side, so that "sensitive values never reach the model" — but it defines the envelope, not where the numbers come from.

Permissions are properly enforced — by the warehouse, with the identity of whoever asks. But the answer is **a snapshot**, and if you want to show it elsewhere, you are showing someone else's numbers.

### Family C — The Live Artifact With Stored Queries

This is the big novelty of the fall. The model explores, then delivers a page where **every chart carries its own query**, rerun when the page is opened.

* **[Claude Data](https://claude.com/changelog/claude-data-generally-available)**, generally available since November 10, 2026: each chart shows its query and the time of its last refresh, on Redshift, BigQuery, ClickHouse, Databricks, Snowflake or a connected app. Two beta features change the game: **certified queries**, approved by the data team and flagged with a badge, which can reuse definitions from dbt, Looker or Cube; and **live sharing**, where colleagues in the organization see the results, with the access of whoever shared, limited to the exact queries of the dashboard. Without live sharing, everyone reloads the data with their own connections.
* **The [ChatGPT Work Data agent](https://openai.com/index/put-data-to-work/)**, announced on September 10, 2026, builds interactive, refreshable dashboards on Snowflake, Databricks, BigQuery, Redshift, ClickHouse or MongoDB. Queries enforce "the existing permissions of the connected account, including table, row and column restrictions". But for a dashboard published as a site, [OpenAI's help center](https://help.openai.com/en/articles/20001518-using-the-data-plugin-in-chatgpt-work-and-codex) warns: "the data used in the analysis is copied into the published site". I found no certification mechanism described.

It's live, often governed, and very well done. But **it lives in the assistant**, for people who have an account there.

### Family D — The Reference to an Already-Executed Result

A finer variant: the agent runs a query, sees the result, gives it a name, and the view draws that name instead of copying the numbers. The open-source tool nao works this way: its agent runs the SQL, sees the rows, names the result (`query_f0ac20cd`), and its *stories* draw that result. The commentary and the chart talk about exactly the same numbers.

The result is executed by the server, often on behalf of the *story*'s owner; it is frozen by default and can be replayed. It is shown wherever the tool stores its results.

### Family E — The Semantic Question, Answered by an Engine

Here, the model writes **neither SQL nor data**: it writes a question with names. "Revenue, by region, compared with last year." A metrics engine answers it, with its own definitions and with the identity of the person looking. That's the `query_metrics` of dbt's MCP server (MetricFlow compiles the SQL), Cube's Semantic SQL, Looker's LookML.

The model sees nothing, unless it asks. The number is the engine's, every time it is shown. And the same text can be shown to a thousand people: each sees their own scope.

### Family F — The Vendor's Widget, Inside the Assistant

[MCP Apps](https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/), an official extension of the MCP protocol since January 26, 2026, lets a server show its own interface in an isolated iframe in the conversation: in Claude, ChatGPT, VS Code, Goose, and since version 0.13 in Open WebUI, the open-source chat you host yourself. Vendors have all rushed in. [Metabase](https://www.metabase.com/docs/latest/ai/mcp) shows interactive charts in Claude, ChatGPT, Cursor and VS Code, enforcing "Metabase's data and collection permissions on every tool call". Databricks has its [Genie One MCP App](https://docs.databricks.com/aws/en/ai-bi/release-notes/2026) (in beta since July), Hex, Evidence, Cube and others have theirs.

Permissions are the vendor's, with the reader's OAuth identity. So you need **two accounts**: one on the assistant, one with the vendor.

### Family G — The Platform's BI Agent, Embedded in Your Application

Finally, platforms are opening their agent and their dashboards to your own applications.

* **Looker**: Conversational Analytics agents [integrate into your applications](https://cloud.google.com/blog/products/business-intelligence/looker-updates-for-agentic-bi-at-next26), generally available since Next '26 (April 22, 2026).
* **Databricks**: an AI/BI dashboard can be [shown to external users](https://docs.databricks.com/aws/en/dashboards/share/embedding/external-embed) without a Databricks account. Your server authenticates as a *service principal*, gets a per-reader token carrying an `external_value`, and queries filter with `__aibi_external_value`. Since December 3, the host application can even read the reader's selections.
* **Cube** offers [chat and dashboard iframes, or a Chat API](https://cube.dev/blog/announcing-embedded-agentic-analytics), with access policies defined in the semantic layer.
* **Microsoft** answers questions on Power BI models directly [in Microsoft 365 Copilot Chat](https://learn.microsoft.com/en-us/fabric/iq/connectors/microsoft-365-copilot-overview), generally available, with the semantic model's row-level and object-level security — and numbers "from the model's last refresh".

It's live, governed, and finally outside the assistant. On one condition: **that your data, your semantics and your permissions live on that platform**, and that you accept its pricing.

### The Table

| Family | Examples | Model sees the data | Who enforces permissions | Live or frozen | Certified | Where to show it |
|---|---|---|---|---|---|---|
| **A. Image or file** | Claude code execution, ChatGPT data analysis | Yes, all of it | Whoever loaded the data | Frozen | No | The chat, a file |
| **B. Spec with data** | Looker and BigQuery CA, Snowflake CoWork, json-render | Yes | The warehouse, requester's identity | Frozen | Upstream (semantic layer) | The platform's chat |
| **C. Live artifact** | Claude Data, ChatGPT Data agent | Yes, while building | The source, reader's or sharer's identity | Live (ChatGPT: frozen once published) | Certified queries in Claude | **In the assistant**, accounts required |
| **D. Reference to a result** | nao | Yes | The server, often on the owner's behalf | Frozen, replayable | Possible | The tool that stores the result |
| **E. Semantic question** | dbt `query_metrics`, Cube, LookML | No, unless it asks | **The engine, reader's identity** | Live | The engine's | Wherever the component runs |
| **F. Vendor widget** | Metabase, Hex, Genie One MCP App | Depends on the tool | The vendor, reader's OAuth | Live | The vendor's | **In the assistant**, two accounts |
| **G. Embedded platform agent** | Looker, Databricks, Cube, Power BI | Yes | The platform: embedded user or service account | Live | The platform's semantic layer | **Your app**, within the platform's ecosystem |

Two axes are enough to read this table: **where the truth of the number lives** — in the message, in a stored query, in an engine queried every time it is shown — and **which identity the answer is for** — the requester, the sharer, a service account, or the person looking.

---

## Four Trends

### 1. The Chart Has Become a Live Artifact

In a single quarter, Claude, ChatGPT, Databricks (Genie Code writes AI/BI dashboards, generally available since July 23) and Snowflake converged: the model explores and sees the numbers, then delivers a page where every chart carries its query, refreshed, versioned, shareable. The image has become the draft mode.

### 2. Governance Goes Through Certified Queries and a Semantic Layer Exposed over MCP

Claude's certified queries, Snowflake's semantic views, Databricks' *metric views*, dbt's MCP server, LookML: the semantic layer is no longer optional, it's **what the agent calls**. The hot question is no longer "does the model write good SQL?", but "which query was approved, by whom, with which parameters?".

### 3. Showing a Chart in the Assistant Is a Commodity

MCP Apps made the isolated iframe the common format of Claude, ChatGPT and the others. Every BI vendor ships its widget there, or will in the coming months. If your pitch is "our chart shows up in Claude", it's no longer a pitch.

### 4. Reader Permissions Are Becoming the Real Differentiator

Two models coexist. **The reader's identity**: everyone signs in, with OAuth, and the source enforces their permissions — Metabase, Power BI, Snowflake, Claude's artifacts by default. It requires one account per reader. **The sharer's or a service account's identity, with bounded parameters**: Claude's live sharing, Databricks' `external_value`, signed iframes. It moves security to an allowlist of queries and values.

None of these platforms serves readers **who have no account with them**, with **permissions carried by your own application**, without handing it a signed token or a service account.

---

## Before Building Anything: My Decision Grid

I'll say it plainly, because it's what I advise on engagements: **in most cases, you shouldn't build anything.**

| Your situation | What I would do |
|---|---|
| Your readers are internal employees who already have Claude or ChatGPT at work | Claude Data, or the ChatGPT Work Data agent. Invest in **certified queries** and in a semantic layer exposed over MCP (dbt, Cube, Looker) |
| All your data and semantics are on a single platform | Its agent and its embedding: Genie and external dashboards at Databricks, Looker, Snowflake CoWork, Power BI and Copilot at Microsoft |
| You already have a BI tool your readers like | Its MCP server and its widget (Metabase, Hex…): your readers keep their permissions, the assistant gains your dashboards |
| An analyst explores a file, once | Let the model draw (family A). It's the simplest, and it's just fine |
| Thousands of readers without an account, in your own application, on an in-house engine or several engines | Here, platforms are no longer enough. That's the case that follows |

---

## The Case No Solution Covered

This year, I worked with **a large retail network**. On paper, the need was ordinary: add a conversational interface to the application its teams use every day. In practice, each constraint ruled out a family.

* **Thousands of readers, without an account.** Store and branch managers, network coordinators, headquarters. None of them has an account on the warehouse, none on a BI tool, none on Claude or ChatGPT. Families C and F are out: they require an account on the assistant, sometimes two.
* **Inside the company's application.** Dashboards had to live in the portal readers already open, next to their other tools — not in a separate conversation.
* **Permissions carried by the application's session.** A store manager only sees their store, a regional director their region. These permissions already exist, in the application. Copying them into a vendor, as user attributes or service tokens, means creating a second source of truth, and therefore a source of drift and leaks.
* **An in-house engine, on several engines.** The company has its own metrics engine, with its calendar and its comparable periods, which sends some queries to a warehouse and others to an embedded analytical database. No platform takes it over without migrating everything onto it: family G is out.
* **Data that doesn't go to the model provider.** For a good share of the numbers, the rule was clear: they don't leave the company. Families A, B and D, where the model reads every row, are out — or else only with a model hosted inside the company's perimeter.
* **Per-seat pricing was impossible.** Do the math with a modest assumption: 3,000 readers at €20 per month is €720,000 per year to show numbers the company already owns.

That left family E — an engine that answers a question — but no product delivered it **inside your own application**, with a model that writes the dashboards and a sandbox for what it writes. So we built that piece. Then we released it as open source.

---

## BI Components: AI Writes Questions, Not Numbers

[BI Components](https://github.com/unytics/bi-components) is a library of HTML tags for dashboards: `<score-card>`, `<bar-chart>`, `<data-table>` and about twenty others. Its principle fits in one sentence: **AI should write questions, not numbers.**

### A Tag Asks a Question, Your Engine Answers It

```html
<score-card measure="revenue" compare="year"></score-card>
<bar-chart measure="revenue" by="region" sort-by="revenue"></bar-chart>
<line-chart measure="average_basket" time="month" breakdown-by="channel"></line-chart>
```

This dashboard contains neither SQL nor data: only names. What `revenue` means, how a comparable period is computed, which database runs the query and what this reader is allowed to see all stay in your engine. It receives names and values ("revenue, by region, compared with last year"), writes its own SQL, and answers.

The engine is yours: an endpoint, a [documented contract](https://unytics.io/bi-components/guides/query-engine/). There are connectors for Cube, the dbt Semantic Layer and Supabase. No engine yet? A measures file next to a CSV or a Parquet file is enough, queried in the browser by DuckDB-WASM; the tags will move to your engine later without changing.

The same text can be shown to a thousand store managers: **each sees their own store**, because it's the engine that enforces, on every query, the permissions of the application's session.

### What the Model Writes Runs in a Sandbox

A dashboard written by a model is code written by a stranger and run at someone else's place. So it runs in an isolated iframe, [with no network](https://unytics.io/bi-components/guides/security/): it can read neither the application, nor its cookies, nor its tokens, nor send anything outside. It can only *ask* the page for data, and the page checks each query before passing it on to the engine. A validator rereads what the model wrote before it is shown, and sends its errors back to the model, which fixes them in one turn. The browser's checks are a first line; **the boundary is your engine.**

### The Agent Reads the Numbers, Then Draws Them

A model that hasn't seen the data can't say "the store is losing 8% in home goods, especially on Saturdays". Nor can it choose the right chart after seeing the shape of the numbers. A dashboard without analysis is a display; what readers ask for is a conversation about their numbers.

So BI Components does both, in this order:

1. **The agent writes its SQL and calls a tool**, `query_data`, describing once the columns it created: a label, and a format from a short list (`eur`, `pct`, `int`, `dec`, a currency; `pct` is a fraction, 0.08 shows as "8%").
2. **The server checks the SQL, registers and signs it**, then runs it **with the permissions of the person in the conversation**, through the same path as the tags. Never with a service account. It returns a **signed identifier**, tied to the permission scope, the result's schema and bounded rows — a few hundred at most, or a summary.
3. **The agent analyzes and comments on** the numbers it saw.
4. **It draws components that refer to that result by its identifier**, instead of copying the values. The dashboard contains no SQL: `by` and `measure` name columns of the result.

```json
{ "sql": "select region, avg(basket) / avg(basket_last_year) - 1 as basket_change from sales group by region",
  "columns": { "basket_change": { "label": "Basket change year over year", "format": "pct" } } }
```

```html
<p>The South-West's average basket is down 8% year over year, especially in home goods.</p>
<bar-chart query="q_7f3a2c" by="region" measure="basket_change" frozen></bar-chart>
```

The commentary and the chart talk about the same numbers, since they come from the same result. The tag carries no values: the model has nothing to copy, so nothing to copy wrong. The chart carries an **"Exploratory"** badge; a certified query, called by its name and parameters instead of SQL, would carry **"Certified"**.

### Live, or Frozen and Dated

A commentary is written at a given moment; a live chart changes. If you don't choose, the answer contradicts itself the next day. So every component that refers to a result can be replayed in two ways:

* **frozen** (`frozen`): it shows the stored result, with its date — "numbers as of December 9, 10 a.m.". The commentary and the chart say the same thing. A "Refresh" button switches back to live;
* **live**: it reruns the stored query with the permissions of the person looking, and the page's filters apply.

A frozen result is only shown to someone with the same permission scope. Forward the answer to a colleague from another region: their chart is replayed live, with their own permissions. It's the main trap of sharing, and it's closed by design.

### Named Queries, Aligned With Certified Queries

BI Components' named queries take the shape that Claude's certified queries have proven: an exact call, parameters bounded by rules (allowed values, patterns, minimum and maximum), a description and hints for the agent. A chart answered by a certified query carries a **"Certified"** badge; a view the model wrote itself, for a question the measures don't cover, carries an **"Exploratory"** badge. The two are never confused on screen: a second revenue figure, computed differently and shown next to the certified one, does more damage than an intrusion attempt.

### In Your Application, in Open WebUI, in Assistants

The same tags run everywhere, with a single script and no build step:

* **in your application**: a page, a portal, React, Vue, Streamlit, your documentation;
* **in Open WebUI**, the open-source chat you host, with the model of your choice — including a model running on your own infrastructure, so the numbers don't leave the company;
* **in Claude and ChatGPT**, through MCP Apps, with each session user's permissions.

It's all open source, under the MIT license, with no per-reader cost.

---

## What BI Components Doesn't Do

* **It's not a BI tool.** No dashboard editor, no scheduling, no user accounts. It puts dashboards in the applications you already have; it doesn't replace them.
* **It doesn't replace your engine.** You need one — your semantic layer, dbt, Cube, or at the very least a measures file. And it's the engine, not the library, that guarantees permissions: an engine that doesn't enforce the session's scope lets everything through.
* **When the agent reads the numbers, they go to the model provider.** Bounded aggregates, never detail rows without your consent, but they do go. That's why reading is disabled until your engine declares it, and why I recommend it first with a model hosted inside your perimeter.
* **It adds latency.** Each read is a call to the engine and extra tokens. In a store, a twenty-second answer no longer gets used.
* **For internal users who already have Claude, Claude Data does better**, with nothing to install. BI Components only makes sense in the last row of the grid.
* **It's young.** One production deployment, the retail network's. I'd rather say so than hide it.

---

## What It Costs

* **Writing an engine, or exposing one.** If your metrics live in scattered queries, you first have to bring them together. That's the real work, and it's useful well beyond dashboards: it's the same engine your agent will call.
* **Writing permissions once, in the right place.** The engine must enforce the session's scope on every query, and deny by default. It's more demanding than a checkbox in a BI tool — but it's the only place they are written.
* **Keeping the vocabulary short.** A model writes a small language well. Every tag or attribute added "for this one case" makes the grammar harder for it. The discipline is saying no.

---

## Key Takeaways

* **The format no longer makes the difference.** Claude, ChatGPT, warehouses and BI vendors all show an interactive chart in the conversation. Don't choose a solution on its demo.
* **Ask the five questions**: does the model see the data, who enforces permissions, live or frozen, certified or improvised, where can it be shown.
* **In most cases, don't build anything.** Internal readers on an enterprise assistant: certified queries and a semantic layer over MCP. A single platform: its agent and its embedding.
* **The case that remains is narrow, but real**: thousands of readers without an account, in your application, on your engine, with your session's permissions. For it, AI should write questions, not numbers — and when it must read the numbers, it reads them through the engine, with the reader's permissions, then refers to them by an identifier.

Ask yourself the question about your own assistant: **the last number it showed, who wrote it — your engine, or the model?**

---

*Sources, accessed on December 9, 2026:*

* *Claude Data: [general availability announcement](https://claude.com/changelog/claude-data-generally-available) (November 10, 2026) and [help article "Get started with Claude Data"](https://support.claude.com/en/articles/17454700-get-started-with-claude-data).*
* *ChatGPT: ["Now everyone can put data to work"](https://openai.com/index/put-data-to-work/) (September 10, 2026) and [Data plugin help article](https://help.openai.com/en/articles/20001518-using-the-data-plugin-in-chatgpt-work-and-codex).*
* *MCP Apps: [January 26, 2026 announcement](https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/); Open WebUI: [0.13.0 release notes](https://github.com/open-webui/open-webui/releases).*
* *Google: [Looker at Next '26](https://cloud.google.com/blog/products/business-intelligence/looker-updates-for-agentic-bi-at-next26) (April 22, 2026) and [Vega-Lite rendering in the Conversational Analytics API](https://docs.cloud.google.com/gemini/data-agents/conversational-analytics-api/render-visualization).*
* *Snowflake: [Snowflake CoWork documentation](https://docs.snowflake.com/user-guide/snowflake-cortex/snowflake-intelligence).*
* *Databricks: [AI/BI 2026 release notes](https://docs.databricks.com/aws/en/ai-bi/release-notes/2026) and [dashboards for external users](https://docs.databricks.com/aws/en/dashboards/share/embedding/external-embed).*
* *Microsoft: [Fabric IQ in Microsoft 365 Copilot Chat](https://learn.microsoft.com/en-us/fabric/iq/connectors/microsoft-365-copilot-overview).*
* *Metabase: [MCP server](https://www.metabase.com/docs/latest/ai/mcp); Cube: [embedded agentic analytics](https://cube.dev/blog/announcing-embedded-agentic-analytics); A2UI: [1.0 announcement](https://developers.googleblog.com/en/a2ui-10-build-delightful-fast-reliable-agentic-experiences/) (November 11, 2026).*
* *BI Components: [documentation](https://unytics.io/bi-components/), [security model](https://unytics.io/bi-components/guides/security/) and [source code](https://github.com/unytics/bi-components).*

---

*Need to put reliable numbers in front of thousands of readers, with or without AI, and not sure which family to choose? [Let's talk about it in a 30-minute data chat](https://unytics.io/book-meeting/).*
