# Beyond the Prompt

Materials for **Beyond the Prompt: Context, Instructions, and Tools**, a one-hour webinar on Tuesday, December 8, 2026. It's session 3 of Tech Talks @ ArCA, a four-part series hosted by Arkansas Coding Academy and the University of Central Arkansas College of Business, Department of Computer Information Systems & Analytics.

Sessions 1 and 2 used Claude in a web browser. This session starts there, with the settings that tell Claude about you once (instructions, memory and capabilities), then moves into the **Claude desktop app**, where those settings are already waiting, and shows what the app adds. From there it runs on one habit: add one thing, then check how much Claude is holding.

1. **Start with nothing,** and read the context gauge.
2. **Your instructions:** they work in every chat. Do they reach the app's Code tab?
3. **Make it repeatable:** have Claude write a small program that makes the result, then change the program and check the diff.
4. **A skill:** know-how Claude loads only when a task needs it.
5. **Connectors:** GitHub, SQL Server and MongoDB, added by clicking.
6. **What a full window costs,** and the 40% line.
7. **Sharing your setup:** from a Project to a folder on GitHub.
8. **An instruction file,** `CLAUDE.md`, for the app's Code tab.
9. **Break it up,** so each part loads only when it's needed.

You don't need to be a programmer, and you don't need anything installed to read the handouts.

## Handouts

| Handout | What's in it |
| --- | --- |
| [Quick reference](handouts/quick-reference.md) | The whole session on one page. Also [as a PDF](https://ghill11.github.io/beyond-the-prompt/files/quick-reference.pdf) to print. |
| [From the browser to the app](handouts/1-from-the-browser-to-the-app.md) | What carries over from the web, where everything is in the app, your instructions, and what the app adds |
| [From a prompt to a generator](handouts/2-from-a-prompt-to-a-generator.md) | Making a model's output repeatable: have it write a small program that makes the result, then change the program and check the diff |
| [Skills](handouts/3-skills.md) | Turning skills on, uploading your own, writing the description, and how a skill loads |
| [Connectors](handouts/4-connectors.md) | Online connectors and desktop extensions, the three from the session, and keeping them safe |
| [Context](handouts/5-context.md) | The context window, what fills it, why a full window works worse, the 40% line, and habits that keep it lean |
| [Sharing your setup](handouts/6-sharing-your-setup.md) | Sharing a Project, sharing a folder on GitHub, and what goes in each file |
| [Break it up](handouts/7-break-it-up.md) | Progressive disclosure for instruction files, what the session measured, and which other tools do the same |

## Demo files

| Folder | What's in it |
| --- | --- |
| [`demos/generator`](demos/generator/) | A Riverbend menu card and the small program that makes it, the same way every time |
| [`demos/skills`](demos/skills/) | The Riverbend announcement skill, and [its ZIP](demos/skills/riverbend-announcement.zip), ready to upload |
| [`demos/connectors`](demos/connectors/) | Two desktop extensions to install in the app, for SQL Server and MongoDB, with the scripts that set up the made-up databases |
| [`demos/github`](demos/github/) | GitHub connected through a file in the project, with a key that can read one repository |
| [`demos/riverbend`](demos/riverbend/) | One small project in three stages: no instructions, one big `CLAUDE.md`, and the same file split up |

Riverbend Coffee, its stores, its sales and its customers are all made up.

## Try it yourself

1. Get the Claude desktop app from [claude.com/download](https://claude.com/download), and sign in with your usual account.
2. Download this repository: the green **Code** button on GitHub, then **Download ZIP**, or the download button on [the session's site](https://ghill11.github.io/beyond-the-prompt/). Unzip it.
3. Follow the handouts in order. Each one says what it needs.

The first time you open one of the demo folders in the app's Code tab, the app asks whether you trust it. Read what's in the folder's `.claude` folder first, then say yes.

## Next session

Session 4, **From Agent to Team: Workflows, Harnesses, and Guardrails** (Wednesday, December 9, 2026), starts where this one ends: a team of AI agents, each one a file in a GitHub repository, with rules they can't skip. It has [its own repo](https://github.com/ghill11/from-agent-to-team), and you don't need this one to follow it.
