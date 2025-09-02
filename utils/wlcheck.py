import discord
from discord import app_commands

def is_whitelisted():
    async def predicate(interaction: discord.Interaction):
        if interaction.user.id not in interaction.client.whitelist:
            await interaction.response.send_message(
                "You are not whitelisted", ephemeral=True
            )
            return False
        return True
    return app_commands.check(predicate)