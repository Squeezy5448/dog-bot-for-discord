import discord
import requests
import random
import aiohttp
from discord.ext import commands
from discord import app_commands
from utils.wlcheck import is_whitelisted

class randomdogMenu1(discord.ui.View):
    def __init__(self):
        super().__init__()
        self.value = None

    @discord.ui.button(label="👁️View", style=discord.ButtonStyle.green)
    async def ViewCallback(self, interaction: discord.Interaction, button: discord.ui.Button):
        view = randomdogMenu2()
        
        response = requests.get("https://random.dog/woof.json")
        url = response.json()["url"]

        view.Pages.append(url)
        view.Index = 0

        embed = view.get_embed(url)
        await interaction.response.edit_message(embed=embed, view=view)
    

class randomdogMenu2(discord.ui.View):
    def __init__(self):
        super().__init__()
        self.Pages = []
        self.Index = -1

    def get_embed(self, url: str):
        embed = discord.Embed(color=discord.Color.blurple())
        embed.set_image(url=url)
        return embed
    
    async def Update_Message(self, interaction: discord.Interaction):
        url = self.Pages[self.Index]
        embed = self.get_embed(url)
        await interaction.response.edit_message(embed=embed, view=self)

    @discord.ui.button(label="⏮️Previous", style=discord.ButtonStyle.danger)
    async def PreviousCallback(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self.Index > 0:
            self.Index -= 1
            await self.Update_Message(interaction)
        else:
            await interaction.response.send_message(f"no previous dog pic!", ephemeral=True)

    @discord.ui.button(label="⏩Next", style=discord.ButtonStyle.success)
    async def NextCallback(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self.Index == len(self.Pages) - 1:
            response = requests.get("https://random.dog/woof.json")
            url = response.json()["url"]
            self.Pages.append(url)

        self.Index += 1
        await self.Update_Message(interaction)

class FunCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.ballresponses = [
            "Yes.", "No.", "Maybe.", "Ask again later.",
            "Definitely!", "Absolutely not.", "Without a doubt.",
            "Not in a million years.", "Signs point to yes.",
            "Better not tell you now."
        ]

    @commands.Cog.listener()
    async def Listener(self):
        print("Fun setup")

    @app_commands.command(name="randomdog", description="Posts a random dog")
    async def randomdog(self, interaction: discord.Interaction):
        view = randomdogMenu1()
        await interaction.response.send_message(f"Click to view your random dog pic!", view=view)

    @app_commands.command(name="8ball", description="Ask a question and the magic 8-ball will answer for you")
    async def ballcommand(self, interaction: discord.Interaction, question: str):
        if question is not None:
            Response = random.choice(self.ballresponses)
            await interaction.response.send_message(f"🎱 The magic 8-ball says.. {Response}")
        else:
            await interaction.response.send_message("Ask the 8ball a question")

    @app_commands.command(name="quote", description="Gives you a random quote you might need")
    async def randomquote(self, interaction: discord.Interaction):
        url = "https://quotes.domiadi.com/api"

        async with aiohttp.ClientSession() as session:
            async with session.get(url) as resp:
                if resp.status != 200:
                    await interaction.response.send_message("couldn't fetch a quote")
                    return

                data = await resp.json()
                quote = data.get("quote")
                author = data.get("from")

        embed = discord.Embed(
            title="Random Quote",
            description=f"\"{quote}\"",
            color=discord.Color.random()
        )
        embed.set_footer(text=f"— {author}")
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="dm", description="Dm someone secretly")
    @is_whitelisted()
    async def dmuser(self, interaction: discord.Interaction, member: discord.Member, message: str):
        if not message:
            await interaction.response.send_message(f"No message to send user", ephemeral=True)
            return
        try:
            await member.send(f"{message}")
            await interaction.response.send_message(f"Sent message to {member}.", ephemeral=True)
        except discord.Forbidden:
            await interaction.response.send_message(f"Cannot dm this user ( might be because their dms might be closed )", ephemeral=True)

    

async def setup(bot):
    await bot.add_cog(FunCog(bot))