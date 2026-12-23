import asyncio
import os

import discord
from discord.ext import commands

import nofail

bot = commands.Bot(command_prefix=commands.when_mentioned, intents=discord.Intents.default())
nofail.protect(bot)


@bot.tree.command()
async def fast(interaction: discord.Interaction):
    await nofail.reply(interaction, "hi")


@bot.tree.command()
async def slow(interaction: discord.Interaction):
    await asyncio.sleep(5)
    await nofail.reply(interaction, "done")


@bot.tree.command()
async def broken(interaction: discord.Interaction):
    print(1 / 0)


@bot.event
async def setup_hook():
    await bot.tree.sync()


bot.run(os.environ["TOKEN"])
