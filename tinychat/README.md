# tinychat

A chat server you can read in one sitting, with the protections a real server needs. Pure Python 3.8+, no dependencies.

**Inspired by** [antirez/smallchat](https://github.com/antirez/smallchat) (the idea of a tiny, readable server). Written from scratch, in Python, with a security focus.

## Run it

```bash
python3 tinychat.py --port 7711
```

Then open two terminals and connect with `nc localhost 7711`. Type to chat; `/help` lists commands (`/nick`, `/who`, `/me`, `/quit`).

## What makes it "secure by default"

| Risk | Protection |
|---|---|
| Someone floods the chat | Token-bucket rate limit per user; repeat offenders are disconnected |
| Huge lines to eat memory | Lines over 512 bytes are rejected |
| Too many connections | Connection cap (`--max-clients`) |
| ANSI escape codes that wipe other users' screens | Control characters are stripped |
| Fake or confusing names | Names must match `[A-Za-z0-9_]{2,16}`, case-insensitive unique |
| Exposed to the internet by accident | Listens on `127.0.0.1` unless you pass `--host` |

## Tests

```bash
python3 -m unittest -v
```

## What I learned building it

- How `asyncio` handles many sockets on one thread (the same idea as `select()` in smallchat).
- Why every server needs limits: memory, rate, connections.
- How a token-bucket rate limiter works (also used by APIs like GitHub's).
