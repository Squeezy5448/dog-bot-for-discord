import discord
import os
from discord.ext import commands
import cohere

# --- CONFIG ---
COHERE_API_KEY = os.getenv("COHERE_API_KEY")
CHARACTER_NAME = os.getenv("CHARACTER_NAME")
CHARACTER_DESC = os.getenv("CHARACTER_DESC")

co = cohere.Client(COHERE_API_KEY)

class AIResponder(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    def ai_reply(self, user_message: str):
        response = co.chat(
            model="command-r",
            message=user_message,
            preamble=f"You are {CHARACTER_NAME}. {CHARACTER_DESC}"
        )
        return response.text

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        if message.author == self.bot.user:
            return

        if self.bot.user.mentioned_in(message):
            cleaned = message.content.replace(f"<@{self.bot.user.id}>", "").replace(f"<@!{self.bot.user.id}>", "").strip()

            if not cleaned:
                cleaned = "Hello!"

            try:
                reply = self.ai_reply(cleaned)
                await message.reply(reply, mention_author=False)
            except Exception as e:
                await message.channel.send(f"Error: {e}")


async def setup(bot):
    await bot.add_cog(AIResponder(bot))