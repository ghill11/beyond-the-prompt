# Beyond the Prompt

Materials for **Beyond the Prompt: Context, Instructions, and Tools**, a one-hour webinar on Tuesday, December 8, 2026. It's session 3 of Tech Talks @ ArCA, a four-part series hosted by Arkansas Coding Academy and the University of Central Arkansas College of Business, Department of Computer Information Systems & Analytics.

Sessions 1 and 2 used Claude in a web browser. This one is a tour of what else it can do, in the **Claude desktop app**: rules you write once, skills, connectors to your own data, and results that come out the same way every time. Then the catch, which is context. It ends with four demos:

1. **Your rules, then a skill:** set a rule on the web, and it's already in the app. Then upload one file, and Claude writes the way your team does.
2. **A connector:** install one, ask about real sales, then ask Claude to delete them. It can't.
3. **A generator:** change one price, and nothing else changes.
4. **All of it, together:** one request, in one project's folder, uses everything above, with GitHub and two databases.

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
| [Break it up](handouts/7-break-it-up.md) | Progressive disclosure for instruction files, what we measured, and which other tools do the same |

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
