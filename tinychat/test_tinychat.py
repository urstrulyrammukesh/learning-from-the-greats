"""Run: python3 -m unittest -v   (from the tinychat folder)"""
import asyncio
import unittest

from tinychat import ChatServer, RateLimiter, clean


class FakeClock:
    def __init__(self):
        self.t = 0.0

    def __call__(self):
        return self.t


class UnitTests(unittest.TestCase):
    def test_clean_strips_escape_codes(self):
        self.assertEqual(clean("hi\x1b[2Jthere\x07"), "hi[2Jthere")

    def test_rate_limiter(self):
        clock = FakeClock()
        rl = RateLimiter(rate=1, burst=2, clock=clock)
        self.assertTrue(rl.allow())
        self.assertTrue(rl.allow())
        self.assertFalse(rl.allow())      # burst used up
        clock.t = 1.0
        self.assertTrue(rl.allow())       # one token back after 1s


class ServerTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.chat = ChatServer(burst=3, rate=0.01, max_strikes=2)
        self.server = await asyncio.start_server(self.chat.on_connect, "127.0.0.1", 0, limit=self.chat.max_line)
        self.port = self.server.sockets[0].getsockname()[1]

    async def asyncTearDown(self):
        self.server.close()
        await self.server.wait_closed()

    async def connect(self):
        r, w = await asyncio.open_connection("127.0.0.1", self.port)
        await self.line(r)                 # welcome line
        return r, w

    async def line(self, r):
        return (await asyncio.wait_for(r.readline(), 2)).decode().strip()

    async def test_message_reaches_other_user(self):
        r1, w1 = await self.connect()
        r2, w2 = await self.connect()
        self.assertIn("joined", await self.line(r1))
        w2.write(b"hello\n")
        self.assertTrue((await self.line(r1)).endswith("> hello"))
        w1.close(); w2.close()

    async def test_bad_and_taken_names(self):
        r1, w1 = await self.connect()
        w1.write(b"/nick ram\n")
        self.assertEqual(await self.line(r1), "* user1 is now ram")
        r2, w2 = await self.connect()
        await self.line(r1)                # "joined"
        w2.write(b"/nick RAM\n")
        self.assertEqual(await self.line(r2), "! that name is taken")
        w2.write(b"/nick <script>\n")
        self.assertIn("names must be", await self.line(r2))
        w1.close(); w2.close()

    async def test_flooding_gets_disconnected(self):
        r, w = await self.connect()
        for _ in range(10):
            w.write(b"spam\n")
        got = []
        while True:
            data = await asyncio.wait_for(r.readline(), 2)
            if not data:
                break
            got.append(data.decode().strip())
        self.assertIn("! slow down", got)   # warned, then kicked (connection closed)


if __name__ == "__main__":
    unittest.main()
