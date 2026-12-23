import asyncio
import unittest

import discord

from nofail.defer import auto_defer, reply


class FakeResponse:
    def __init__(self):
        self.sent = []
        self.deferred = False

    def is_done(self):
        return self.deferred or bool(self.sent)

    async def defer(self, thinking=False):
        self.deferred = True

    async def send_message(self, content=None, **options):
        self.sent.append(content)


class FakeFollowup:
    def __init__(self):
        self.sent = []

    async def send(self, content=None, **options):
        self.sent.append(content)


class FakeInteraction:
    type = discord.InteractionType.application_command

    def __init__(self):
        self.extras = {}
        self.response = FakeResponse()
        self.followup = FakeFollowup()


class FakeTree:
    async def interaction_check(self, interaction):
        return True


class DeferTest(unittest.IsolatedAsyncioTestCase):
    async def run_command(self, seconds):
        tree = FakeTree()
        auto_defer(tree, 0.05)
        interaction = FakeInteraction()
        await tree.interaction_check(interaction)
        await asyncio.sleep(seconds)
        await reply(interaction, "done")
        return interaction

    async def test_fast_command(self):
        interaction = await self.run_command(0)
        self.assertFalse(interaction.response.deferred)
        self.assertEqual(interaction.response.sent, ["done"])

    async def test_slow_command(self):
        interaction = await self.run_command(0.2)
        self.assertTrue(interaction.response.deferred)
        self.assertEqual(interaction.followup.sent, ["done"])


if __name__ == "__main__":
    unittest.main()
