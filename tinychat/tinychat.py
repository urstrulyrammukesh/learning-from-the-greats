#!/usr/bin/env python3
"""tinychat: a small chat server with secure defaults.

Idea inspired by antirez/smallchat (a whole chat server you can read in one
sitting). Written from scratch in Python with asyncio, plus the protections a
real server needs: name rules, line-length limits, flood control and a
connection cap.

Run:     python3 tinychat.py --port 7711
Connect: nc localhost 7711     (or: telnet localhost 7711)
"""
import argparse
import asyncio
import re
import time

NAME_RE = re.compile(r"^[A-Za-z0-9_]{2,16}$")
HELP = (
    "commands:\n"
    "  /nick NAME   change your name (2-16 letters, digits or _)\n"
    "  /who         list who is online\n"
    "  /me TEXT     send an action\n"
    "  /quit        leave\n"
)


def clean(text):
    """Remove control characters so nobody can mess up other terminals
    (for example with ANSI escape codes that clear the screen)."""
    return "".join(ch for ch in text if ch.isprintable())


class RateLimiter:
    """Token bucket: `rate` messages per second, bursts up to `burst`."""

    def __init__(self, rate, burst, clock=time.monotonic):
        self.rate, self.burst, self.clock = rate, burst, clock
        self.tokens, self.last = float(burst), clock()

    def allow(self):
        now = self.clock()
        self.tokens = min(self.burst, self.tokens + (now - self.last) * self.rate)
        self.last = now
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False


class Client:
    def __init__(self, writer, name, limiter):
        self.writer, self.name, self.limiter = writer, name, limiter
        self.strikes = 0

    def send(self, text):
        try:
            self.writer.write((text + "\n").encode())
        except Exception:
            pass


class ChatServer:
    def __init__(self, max_clients=50, max_line=512, rate=2.0, burst=5, max_strikes=10):
        self.clients = {}            # name -> Client
        self.max_clients = max_clients
        self.max_line = max_line
        self.rate, self.burst, self.max_strikes = rate, burst, max_strikes
        self.next_id = 1

    # ---- helpers -------------------------------------------------------
    def broadcast(self, text, skip=None):
        for c in list(self.clients.values()):
            if c is not skip:
                c.send(text)

    def fresh_name(self):
        while True:
            name = "user%d" % self.next_id
            self.next_id += 1
            if name not in self.clients:
                return name

    def rename(self, client, new):
        if not NAME_RE.match(new):
            return "names must be 2-16 letters, digits or _"
        if new.lower() in (n.lower() for n in self.clients):
            return "that name is taken"
        old = client.name
        del self.clients[old]
        client.name = new
        self.clients[new] = client
        self.broadcast("* %s is now %s" % (old, new))
        return None

    # ---- one line of input --------------------------------------------
    def handle_line(self, client, line):
        """Returns False when the client should be disconnected."""
        line = clean(line).strip()
        if not line:
            return True
        if not client.limiter.allow():
            client.strikes += 1
            client.send("! slow down")
            return client.strikes < self.max_strikes
        if line.startswith("/"):
            cmd, _, arg = line.partition(" ")
            cmd = cmd.lower()
            if cmd == "/quit":
                return False
            if cmd == "/nick":
                err = self.rename(client, arg.strip())
                if err:
                    client.send("! " + err)
            elif cmd == "/who":
                client.send("online: " + ", ".join(sorted(self.clients)))
            elif cmd == "/me" and arg.strip():
                self.broadcast("* %s %s" % (client.name, arg.strip()))
            else:
                client.send(HELP.rstrip())
            return True
        self.broadcast("%s> %s" % (client.name, line), skip=client)
        return True

    # ---- one connection ------------------------------------------------
    async def on_connect(self, reader, writer):
        if len(self.clients) >= self.max_clients:
            writer.write(b"! server full, try later\n")
            await writer.drain()
            writer.close()
            return
        client = Client(writer, self.fresh_name(), RateLimiter(self.rate, self.burst))
        self.clients[client.name] = client
        client.send("welcome to tinychat, you are %s. type /help" % client.name)
        self.broadcast("* %s joined" % client.name, skip=client)
        try:
            while True:
                try:
                    raw = await reader.readuntil(b"\n")
                except asyncio.LimitOverrunError:
                    client.send("! line too long")
                    break
                except asyncio.IncompleteReadError:
                    break
                if not self.handle_line(client, raw.decode("utf-8", "replace")):
                    break
                await writer.drain()
        finally:
            self.clients.pop(client.name, None)
            self.broadcast("* %s left" % client.name)
            writer.close()

    async def serve(self, host, port):
        server = await asyncio.start_server(self.on_connect, host, port, limit=self.max_line)
        print("tinychat listening on %s:%d" % (host, port))
        async with server:
            await server.serve_forever()


def main():
    p = argparse.ArgumentParser(description="A small chat server with secure defaults.")
    p.add_argument("--host", default="127.0.0.1", help="address to listen on (default: localhost only)")
    p.add_argument("--port", type=int, default=7711)
    p.add_argument("--max-clients", type=int, default=50)
    a = p.parse_args()
    try:
        asyncio.run(ChatServer(max_clients=a.max_clients).serve(a.host, a.port))
    except KeyboardInterrupt:
        print("\nbye")


if __name__ == "__main__":
    main()
