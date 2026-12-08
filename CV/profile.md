# Profile

Everything true about my career, in one place. The CVs (`full.md`, `short.md`) are written from this file.
Write more here than any CV needs. A `TODO` means unknown: it is left out of the CVs until filled in.

## Basics

- **Name:** Mgrdich Minasian
- **Title:** Forward Deployed Engineer (on the Provectus card). LinkedIn title: Technical Lead.
- **Company:** Provectus
- **Location:** Toronto, Canada
- **GitHub:** https://github.com/Mgrdich
- **Work email:** TODO
- **Personal email:** TODO
- **LinkedIn:** https://www.linkedin.com/in/mgrdich-minasian
- **Tagline (one line under the title on the short card):** TODO
- **Summary:** TODO: 3–5 sentences in my own words

## Experience

Newest first. Client names are confidential: use the descriptions below, never the real name.

Source for employers, titles and dates: LinkedIn screenshots supplied 2026-12-08.

**Provectus** — full-time, 2022-03 – present. Every client engagement below is Provectus work.

- Technical Lead, 2025-03 – present. LinkedIn: "Engineering Team Lead at Provectus, driving AI-powered innovation and leading a team that designs and builds scalable systems." (rest of the description was cut off in the screenshot)
- Senior Software Engineer, 2022-03 – 2025-06 (dates overlap as listed on LinkedIn). Full-stack, front-end focused: scalable, high-performance web applications with React and modern JavaScript, contributing from API design to infrastructure.
  - Advanced front-end features in React with attention to performance, accessibility and user experience.
  - Back-end services and APIs in whatever language the project uses.
  - Evaluated new technologies, tools and front-end patterns to guide architecture; led front-end architecture and long-term technical strategy discussions.
  - Built internal demos and prototypes; presented at demo days and knowledge-sharing sessions.
  - Defined, documented and promoted standards for code quality, structure and design consistency.
  - Code reviews and mentoring for junior and mid-level engineers; internal talks and documentation.
  - LinkedIn skill tags: React.js, Docker (+8 not visible).
  - Rule from me (2026-12-08): wherever React is listed, list TypeScript next to it.

**EveryMatrix Ltd** — Frontend Developer, full-time, 2019-04 – 2022-03, Armenia. Details at the end of this section.

<!-- TODO: a "Mathematics Tutor" entry follows EveryMatrix on LinkedIn but was cut off; education was not in the screenshots. -->

### Ticketing platform, global live-entertainment company (2025 – present, full-time)

- Tech lead of a 7-engineer delivery unit that owns the payments service of the client's ticketing platform; leads its application development.
- The unit is one of the top performers by value delivered across the client's engineering organization, as the customer's own reports show.
- How: brought in spec-driven development and the newest AI-native engineering practices, built the AI harness and agentic workflows the team ships with, and set how people and agents work together.
- The team delivered a major phase one month ahead of schedule.
- Stack: Kotlin, Java, Spring Boot, React, TypeScript, Redux; Python for plugins and scripts; AWS services (TODO: which ones).
- TODO: scale, the numbers behind "top performer".

### AI knowledge base, same client

- Secured the proof of concept and owned the build of an AI knowledge base over the client's microservices landscape, so engineers can query how services fit together.
- Status: in use across the whole company, distributed through the plugin marketplace with tools he created. (The company is the ticketing client; confirmed 2026-12-08.)
- Stack: Python, qmd, Bash.
- TODO: dates, how many services / users.

### Enterprise Claude activations (2026)

- Leads Claude activations for enterprises across industries, from manufacturing to online gaming. Solution architect for a global bike-components manufacturer and for the people team of an online gaming company.
- Takes teams from use-case discovery to agents running in daily work.
- Builds the MCP servers that connect Claude to company systems and share approved agents and skills across teams.
- Two activations so far.
- Built the workshop tool used in the activations: it onboards everyone who takes part on how to use agentic tools and keeps data on the participants. Built and deployed end to end by me.
  - Stack (checked in the repository 2026-12-08): TypeScript on Cloudflare Workers, Cloudflare D1 databases, static assets served by the Worker, scheduled (cron) triggers, email one-time-code sign-in, custom domains, GitHub Actions CI, Playwright end-to-end tests.
  - Note: I said "CloudFront" when describing it; the repository deploys to Cloudflare, so the CVs say Cloudflare. Confirm.
- Stack: Claude, Claude Code, MCP servers, Claude Skills.
- TODO: team sizes, what the agents do, measured results.

### CI for the agentic era (concept, in pilot)

- Problem: when agent factories open pull requests faster than people can review them, review, testing and merge become the bottleneck.
- His concept has agents review, test and gate changes at that volume. He is piloting it on a production codebase.
- Early result: promising. Developers get their merge requests merged faster and lose less time waiting.
- Stack: Claude Agent SDK and Claude Code workflows; LangChain and LangGraph used in the research for it. Needs an understanding of each language in the codebase and how its build process works.
- TODO: since when, numbers.

### Internal agentic development framework

- Built the MCP server that lets coding agents pull approved agents and skills from a shared plugin repository.
- Stack: TypeScript and the MCP library (SDK).
- TODO: dates, adoption.

### AI strategy engagement, location-intelligence company (2025)

- Applied Anthropic's way of development and deployment process to the client.
- TODO: what was delivered, team size.

### Web-based media workspace, media production company (2023 – 2025)

Client is confidential: say "media production company". Came after the media-asset/SSML project, so it is listed above it (newest first).

- Role: Principal Engineer on the team.
- The product: a very large browser application for video annotation, with its own file system and video conferencing; in effect an operating system on the web.
- My part: created a big event-driven platform for communication between the large applications inside it (file system, notifications, inbox and others).
- My part: turned it into a desktop application with Electron, did the same work with Tauri, and handled all of its CI/CD pipeline.
- Related public trace: the Electron and `window.open` issues I filed upstream in mid-2023 (see Open source).
- Stack: React, TypeScript, Python, FastAPI, Electron, Tauri, AWS services (TODO: which ones).
- TODO: what the pipelines ran on, team size.

### Media-asset and speech-production system, audiobook publisher (2022 – 2023)

One project, not two: the SSML editor is part of the media-asset system (confirmed 2026-12-08). The client is an audiobook publisher that is part of a media group.

- Role: Senior Engineer. Built and ran the system.
- Built a text-to-speech engine, annotation that follows the book while it is being read, and text-to-speech features that let the same text be read in different ways.
- 2022: built the web-based SSML editor for speech production, then added role-based review workflows.
- Stack: React, TypeScript, inline SVG, Quill.
- TODO: back end and speech service, scale.

### EveryMatrix Ltd — Frontend Developer (2019-04 – 2022-03, Armenia)

- Supported a large legacy web app: maintained AngularJS code, migrated jQuery components into AngularJS, and optimized front-end API usage.
- Maintained and refactored legacy AngularJS components for readability and performance.
- Identified jQuery-heavy sections and migrated them into AngularJS directives and services.
- Kept compatibility with existing features; unit and regression testing.
- Worked with back-end and front-end teams to optimize API calls: caching, debouncing, local and session storage strategies.
- Code reviews focused on best practices and maintainability; mentored new members of the front-end team; documented changes.

## Certifications

- Claude Certified Architect — Professional, 2026
- Claude Certified Architect — Foundations, 2026
- Claude Certified Developer — Foundations, 2026
- Claude Certified Associate — Foundations, 2026

## Expertise

High level (used on the short card):

- **Agentic AI:** Claude-native agent platforms, MCP servers, Claude Skills
- **AI product delivery:** use-case discovery, Claude activations, proofs of concept
- **Application development:** browser, mobile, backend services and native desktop applications
- **Modernization:** making legacy codebases AI-ready, documentation-driven refactoring
- **Technical leadership:** client-facing tech lead, estimation, team onboarding
- **AI-native development:** spec-driven development, Claude Code, agent workflows

Detailed (languages, frameworks, cloud, tools; used on the full CV):

Collected from GitHub (own repositories and merged pull requests) and LinkedIn on 2026-12-08. Remove anything I would not want to be interviewed on.

- **Languages:** TypeScript, JavaScript, Go, Python, Java, Kotlin
- **Front end:** React, Redux, React Query, Next.js, Vue and Nuxt, AngularJS, jQuery, React Native, Electron, Tauri, styled-components, Material UI, Vite
- **Back end:** Node.js, Express, Spring Boot, FastAPI, Cloudflare Workers, REST APIs, WebSockets (socket.io), microservices
- **Data and messaging:** Apache Kafka (through Kafka UI), MongoDB, Redis, MySQL, RabbitMQ, Firebase, Cloudflare D1
- **AI and agents:** Claude, Claude Code, MCP servers, Claude Skills, LangChain, LangGraph, agentic workflows, spec-driven development
- **Cloud and tooling:** AWS, Docker, Git and GitHub Actions, pnpm, React Testing Library, Playwright
- TODO: cloud platforms, CI systems and databases used on client work, which GitHub does not show.

## Education

- TODO

## Languages

- English: native
- Arabic: native
- Armenian: native
- French: beginner

## Open source, talks, writing

Open-source contributor since before AI coding tools. Counts below are merged pull requests on GitHub (checked 2026-12-08).

- **Kafka UI** (open-source web UI for managing Apache Kafka clusters), React/TypeScript front end:
  - `provectus/kafka-ui`: 34 merged PRs, 2022-03 to 2023-01. Examples: live tailing improvements, consumer-group sort order, 404 handling for manual routes, loading states, migrating tests off Enzyme.
  - `kafbat/kafka-ui` (the project's continuation): 9 merged PRs, 2024-02 to 2024-05. Examples: Messages API v2, table types refactor, removing lodash, dependency housekeeping, React Query devtools.
- **Motion** (`motiondivision/motion`, React animation library, formerly Framer Motion): 1 merged PR, 2023-11, "Context Window functionality".
- **Issues found and reported upstream:** 24 issues filed in other projects' public repositories (checked 2026-12-08), 13 of them in Kafka UI. Outside Kafka UI:
  - Go itself: `golang/go#66954`, "cmd/go: reject leading dot in module name". Found a bug in the Go toolchain while building an API, debugged it myself down to module names with a leading dot, and reported it with a reproduction (2024-04, Go 1.22.1). Closed as completed 2026-03-13.
  - Electron ecosystem: `electron/windows-installer#475` (missing documentation for `fixUpPaths` options, 2023-06, completed); `castlabs/electron-releases#160` (requests to DRMToday license servers rejected with 403, 2023-06, completed); `cryptagon/portal-windows#4` (obsolete `webPreferences` properties in Electron v25, 2023-06, open).
  - React libraries: `floating-ui/floating-ui#2421` (`useHover` with `window.open`-rendered components, 2023-07, completed); `motiondivision/motion#2270` (events picking the wrong window with `window.open` portals, 2023-08, completed; my Motion PR followed); `auth0/auth0-react#545` (TypeScript typing of `logout`, 2023-06, completed).
  - Security: `LinusU/node-appdmg#235` (prototype pollution in the `async` dependency, 2023-11, completed).
  - Other: `cockpit-project/cockpit#20220` (build improvements for Arm and Wasm, 2024-03, closed as not planned).
<!-- Own Go repositories on GitHub are personal practice projects, not open-source contributions. Keep them off the CVs unless asked. -->
- Talks, writing: TODO
