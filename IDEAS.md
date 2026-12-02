# My own ideas, built from what the greats taught me

Each idea mixes lessons from two or more repos with a problem I (or my college) actually have. None of these copy code; they copy *ways of thinking*.

| # | Idea | Built from | What it is | Status |
|---|---|---|---|---|
| 1 | **tinychat** | antirez/smallchat (small readable server) + jessfraz (secure defaults) + tj/commander (clean CLI) | A chat server under 250 lines of Python with rate limits, name rules and safe input handling. Great to explain in interviews: sockets, async, abuse protection. | ✅ Built: [`tinychat/`](tinychat) |
| 2 | **campus-scan** | fabpot/local-php-security-checker + sindresorhus/awesome (awesome-security) | A CLI that reads `requirements.txt` / `package.json` and warns about packages with known vulnerabilities, using the free OSV.dev database. | ✅ Built as a website: [DepShield](https://github.com/urstrulyrammukesh/depshield) |
| 3 | **nano-tutor** | karpathy/nanoGPT + getify/You-Dont-Know-JS | Train a tiny character-level model on my own DSA notes; it autocompletes explanations. Teaches me how LLMs really learn. | Idea |
| 4 | **kilo-notes** | antirez/kilo + ThePrimeagen/vim-be-good | A terminal note editor with a built-in "flash card" mode for CS fundamentals (from jwasham's flash cards idea). | Idea |
| 5 | **log-watch** | torvalds/linux (how logs are written) + defunkt/gist (tiny useful CLI) | Watches `auth.log`, spots brute-force SSH attempts, prints a summary. Extends my existing log-analyzer. | Idea |
| 6 | **lab-in-a-box** | jessfraz/dockerfiles + bradfitz/homelab | One `docker compose up` gives a safe practice lab: a vulnerable web app + Kali tools, all isolated. For CTF practice in the college club. | Idea |
| 7 | **placement-tracker** | jwasham/coding-interview-university + kentcdodds (testing) | A website where every student ticks off topics; tested with real user-flow tests. | Idea |
| 8 | **3d-network-map** | mrdoob/three.js + Eureka3D | Visualise a network scan (hosts, open ports) as a 3D graph you can click. | Idea |
| 9 | **fast-portfolio** | paulirish/lite-youtube-embed + addyosmani/critical | Make my portfolio score 100 on Lighthouse; write a blog post on what changed. | Idea |
| 10 | **secure-api-starter** | tiangolo/FastAPI + mitsuhiko (minimal deps) | A FastAPI template with login, rate limiting and security headers done right, for Clinora. | Idea |
| 11 | **tinygit** | codecrafters-io/build-your-own-x ("Build your own Git") + antirez (small readable code) | Git written from scratch in Python: real blobs, trees, commits and branches that the real `git` can read. | ✅ Built: [tinygit](https://github.com/urstrulyrammukesh/tinygit) |

## How I turn a mix into my own idea

1. Pick **one lesson** from a great repo (e.g. "keep it under 250 lines").
2. Pick **one real problem** I have (e.g. "I want to understand servers for interviews").
3. Build the **smallest version** that works (Karpathy's rule).
4. Add **one security angle** (my career direction).
5. Write a README that explains it simply (Dan Abramov's rule).
