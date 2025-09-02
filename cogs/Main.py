import discord
from discord.ext import commands
from discord import app_commands

class AccessControl(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="whitelist", description="Lets a user to use certain commands.")
    @app_commands.checks.has_permissions(administrator=True)
    async def whitelist_add(self, interaction: discord.Interaction, member: discord.Member):
        if member.id == self.bot.user.id:
            await interaction.response.send_message(f"you trying to whitelist me???")
            return
        self.bot.whitelist.add(member.id)
        await interaction.response.send_message(f"{member} whitelisted.")

    @app_commands.command(name="blacklist", description="Prevents a certain user to use some commands")
    @app_commands.checks.has_permissions(administrator=True)
    async def blacklist_add(self, interaction: discord.Interaction, member: discord.Member):
        if member.id == self.bot.user.id:
            await interaction.response.send_message(f"im watching you")
            return
        if member.id in self.bot.whitelist:
            self.bot.whitelist.remove(member.id)
            await interaction.response.send_message(f"{member} removed from whitelist.")
        else:
            await interaction.response.send_message(f"{member} is not in the whitelist.")

async def setup(bot: commands.Bot):
    await bot.add_cog(AccessControl(bot))