import os
import discord
from discord import app_commands
from dotenv import load_dotenv

load_dotenv()                          # citește .env
TOKEN = os.getenv("DISCORD_TOKEN")

class GradesBot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)   # aici stau slash commands

    async def setup_hook(self):
        await self.tree.sync()         # trimite comenzile la Discord

bot = GradesBot()

#bot responds to some events
@bot.event
async def on_ready():
    print(f"Conectat ca {bot.user}")
@bot.event
async def on_message_edit(before:discord.Message,after:discord.Message):
    await after.channel.send(f"{after.author.display_name} a editat un mesaj 👀")

#bot responds to some commands
@bot.tree.command(name="ping", description="Verifică dacă botul e online")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("pong 🏓")
@bot.tree.command(name="salut", description="Te voi saluta!")
async def salut(interaction:discord.Interaction):
    await interaction.response.send_message("salut! ")


bot.run(TOKEN)