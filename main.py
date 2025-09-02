## Imports
import asyncio
import discord
import os
import requests
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv

load_dotenv()
## Variables
intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!",intents=intents)
token = os.getenv('TOKEN')

bot.whitelist = set()

@bot.event
async def on_ready():
    await bot.change_presence(status=discord.Status.idle, activity=discord.Game('knows what evil he can do but cant prove it'))
    print("the dog has awakened")
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} command(s)")
    except Exception as e:
         print(e)

async def loadcogs():
    for fileName in os.listdir('./cogs'):
        if fileName.endswith('.py'):
            await bot.load_extension(f'cogs.{fileName[:-3]}')

async def main():
    await loadcogs()
    await bot.start(token)

if __name__ == "__main__":
    asyncio.run(main())