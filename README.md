# Learning from the Greats

I follow 25 of the best-known developers on GitHub. This repo is my notes on **what each of them built that is actually useful to me** (a CSE student at NIT Srinagar who wants to become a cybersecurity engineer and do well in placements), **what I take from it**, and **my own project idea built from those lessons**.

> I am not copying anyone's code. I read their repos, write down the lesson, and build my own version from scratch.

- [`IDEAS.md`](IDEAS.md): 11 original project ideas I made by combining what I learned
- [`tinychat/`](tinychat): the first idea, built: a small, secure-by-default chat server in pure Python
- [`STUDY_PLAN.md`](STUDY_PLAN.md): the 12-week order in which I'm reading these repos

---

## The short list: the 10 repos that matter most for me

| # | Repo | By | Why it matters to me | What I'll do with it |
|---|---|---|---|---|
| 1 | [coding-interview-university](https://github.com/jwasham/coding-interview-university) | John Washam | A complete CS study plan written by someone who got hired at Amazon this way | My placement checklist for DSA + CS fundamentals |
| 2 | [You-Dont-Know-JS](https://github.com/getify/You-Dont-Know-JS) | Kyle Simpson | Explains *how* JavaScript really works (scope, closures, `this`, async) | Read one chapter a week; my portfolio and Eureka3D are JS |
| 3 | [smallchat](https://github.com/antirez/smallchat) | Salvatore Sanfilippo (Redis) | A whole chat server in ~200 lines of C: how a server, sockets and clients really fit together | Inspired my own [`tinychat`](tinychat) (written from scratch in Python) |
| 4 | [kilo](https://github.com/antirez/kilo) | Salvatore Sanfilippo | A real text editor in under 1000 lines | Learn terminals, raw mode and file I/O by reading small code |
| 5 | [nanoGPT](https://github.com/karpathy/nanoGPT) + [LLM101n](https://github.com/karpathy/LLM101n) | Andrej Karpathy | The simplest code that trains a GPT; teaches how modern AI actually works | Understand AI well enough to explain it in interviews |
| 6 | [linux](https://github.com/torvalds/linux) | Linus Torvalds | The kernel every server runs on; security work lives close to it | Read `kernel/`, `net/` and `security/` slowly, one file at a time |
| 7 | [dockerfiles](https://github.com/jessfraz/dockerfiles) | Jess Frazelle (container security) | Shows how to run tools isolated in containers | Run my security tools (nmap, wireshark) in containers |
| 8 | [50projects50days](https://github.com/bradtraversy/50projects50days) | Brad Traversy | 50 small HTML/CSS/JS projects, each one teaches one idea | Speed-build front-end skill; ideas for portfolio widgets |
| 9 | [commander.js](https://github.com/tj/commander.js) + [git-extras](https://github.com/tj/git-extras) | TJ Holowaychuk | How to design clean command-line tools | Make my security scripts real CLI tools with `--help` |
| 10 | [awesome](https://github.com/sindresorhus/awesome) | Sindre Sorhus | The index of every "awesome list" (security, Python, CTF...) | My starting point for any new topic: awesome-security, awesome-ctf |

---

## Every creator I follow, and their best repo for me

Stars are rounded, checked December 2026. Some people's most famous work lives in an organisation account, so I list both.

| Creator | Known for | Their best repo for me | Lesson I take |
|---|---|---|---|
| **torvalds** | Linux, Git | [linux](https://github.com/torvalds/linux) (257k★) | Small, reviewed patches. Clear commit messages. |
| **gaearon** (Dan Abramov) | React, Redux | [overreacted.io](https://github.com/gaearon/overreacted.io) (blog) | Explain hard ideas in simple words, like a blog post. |
| **yyx990803** (Evan You) | Vue, Vite | [build-your-own-mint](https://github.com/yyx990803/build-your-own-mint) | Build tools for your *own* life first. (Vue itself: [vuejs/core](https://github.com/vuejs/core)) |
| **sindresorhus** | 1000+ npm packages | [awesome](https://github.com/sindresorhus/awesome) (545k★) | Small modules that do one thing well. |
| **tj** | Express, Koa | [commander.js](https://github.com/tj/commander.js) (28k★) | A good CLI is a product. |
| **karpathy** | AI education | [nanoGPT](https://github.com/karpathy/nanoGPT) (65k★) | Make the smallest version that works, then explain it. |
| **addyosmani** | Web performance | [essential-js-design-patterns](https://github.com/addyosmani/essential-js-design-patterns) | Patterns: module, observer, factory. |
| **getify** (Kyle Simpson) | JS deep-dives | [You-Dont-Know-JS](https://github.com/getify/You-Dont-Know-JS) (184k★) | Don't just use a language; understand it. |
| **kentcdodds** | Testing, React | [bookshelf](https://github.com/kentcdodds/bookshelf) | Write tests the way a user uses your app. |
| **ThePrimeagen** | Vim, performance | [vim-be-good](https://github.com/ThePrimeagen/vim-be-good) | Practise tools until they're muscle memory. |
| **mitsuhiko** (Armin Ronacher) | Flask, Jinja | [minijinja](https://github.com/mitsuhiko/minijinja) (Flask: [pallets/flask](https://github.com/pallets/flask)) | Minimal dependencies, great docs. |
| **antirez** | Redis | [smallchat](https://github.com/antirez/smallchat) + [kilo](https://github.com/antirez/kilo) | Readable small programs beat big clever ones. |
| **gvanrossum** | Python | [patma](https://github.com/gvanrossum/patma) | How a language feature is proposed and designed (PEP 634). |
| **rauchg** | Vercel, Next.js | [wifi-password](https://github.com/rauchg/wifi-password) | A 30-line script can be a loved project. |
| **mrdoob** | three.js | [three.js](https://github.com/mrdoob/three.js) (120k★) | The 3D library behind my Eureka3D project. |
| **fabpot** | Symfony | [local-php-security-checker](https://github.com/fabpot/local-php-security-checker) | Security tooling: check dependencies for known CVEs. |
| **jessfraz** | Containers, security | [dockerfiles](https://github.com/jessfraz/dockerfiles) (13k★) | Isolate everything. |
| **defunkt** | GitHub co-founder | [gist](https://github.com/defunkt/gist) | Tiny CLIs that save a few seconds, many times a day. |
| **bradfitz** | Go, Tailscale | [homelab](https://github.com/bradfitz/homelab) | Run your own servers to really learn networking. |
| **dhh** | Ruby on Rails | Rails: [rails/rails](https://github.com/rails/rails) | Convention over configuration. |
| **paulirish** | Chrome DevTools | [lite-youtube-embed](https://github.com/paulirish/lite-youtube-embed) | Measure speed; ship less code. |
| **tiangolo** | FastAPI | FastAPI: [fastapi/fastapi](https://github.com/fastapi/fastapi) | Type hints + great docs = fast learning curve. |
| **shadcn** | shadcn/ui | shadcn/ui: [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | Give people code they own, not a black box. |
| **jwasham** | Interview prep | [coding-interview-university](https://github.com/jwasham/coding-interview-university) (365k★) | A public study plan keeps you honest. |
| **bradtraversy** | Web tutorials | [50projects50days](https://github.com/bradtraversy/50projects50days) (40k★) | Build many small things. |

---

## More great repos from across GitHub

Not from the 25 people I follow, but among the most useful repos on GitHub for my goals. All are in my [Stars list](https://github.com/stars/urstrulyrammukesh/lists/learning-from-the-greats).

| Repo | Why it matters to me |
|---|---|
| [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x) | Guides to build your own Git, database, shell, server. I used it to build [tinygit](https://github.com/urstrulyrammukesh/tinygit). |
| [system-design-primer](https://github.com/donnemartin/system-design-primer) | The standard free guide for system design interviews |
| [ossu/computer-science](https://github.com/ossu/computer-science) | A full free CS degree from free courses, to fill gaps |
| [OWASP CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries) | Official short guides to secure logins, passwords, APIs |
| [the-book-of-secret-knowledge](https://github.com/trimstray/the-book-of-secret-knowledge) | Linux, networking and security commands and tools |
| [SecLists](https://github.com/danielmiessler/SecLists) | Wordlists used in authorised security testing and CTFs |
| [TheAlgorithms/Python](https://github.com/TheAlgorithms/Python) | Clean Python versions of almost every algorithm |
| [public-apis](https://github.com/public-apis/public-apis) | Free APIs: a source of ideas for new projects |

## Can I make my own idea from all of this?

Yes. Every good project is a mix of ideas that already exist. The trick is to combine **a lesson** (small readable code, secure defaults, a good CLI) with **a problem I actually have**. See [`IDEAS.md`](IDEAS.md) for eleven of them. The first one, [`tinychat`](tinychat), is already built.

## Author

**Ram Mukesh Yadav**, CSE @ NIT Srinagar · [Portfolio](https://urstrulyrammukesh.github.io) · [GitHub](https://github.com/urstrulyrammukesh)
