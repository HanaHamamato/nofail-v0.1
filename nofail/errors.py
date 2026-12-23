import logging

import discord
from discord import app_commands

from .defer import reply

log = logging.getLogger("nofail")


def pick_message(error, message):
    if isinstance(error, app_commands.CommandOnCooldown):
        return f"slow down, try again in {error.retry_after:.0f}s"
    if isinstance(error, app_commands.BotMissingPermissions):
        return "i don't have permission to do that"
    if isinstance(error, app_commands.CheckFailure):
        return "you can't use this command"
    if isinstance(getattr(error, "original", None), discord.Forbidden):
        return "i don't have permission to do that"
    return message


def handle_errors(tree, message):
    async def on_error(interaction, error):
        command = interaction.command
        if command and command._has_any_error_handlers():
            return

        if not isinstance(error, app_commands.CheckFailure):
            name = command.qualified_name if command else "unknown"
            log.error("command %s crashed", name, exc_info=error)

        try:
            await reply(interaction, pick_message(error, message), ephemeral=True)
        except (discord.HTTPException, discord.InteractionResponded):
            log.warning("could not tell the user about the error")

    tree.error(on_error)
