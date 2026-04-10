import discord
import os
from dotenv import load_dotenv
load_dotenv()

print("Lancement du bot...")
bot = discord.Client(intents=discord.Intents.all())

@bot.event
async def on_ready():
    print("Bot allumé !")

@bot.event
async def on_message(message: discord.message):
    if message.content == "Miaou":
        channel = message.channel
        await channel.send("Miou miou my friend")
    if message.content.lower() == "wouf":
        channel = message.channel
        await channel.send("What do you mean ?")
    if message.content.lower() == "orion":
        channel = message.channel
        await channel.send("Quoi le neuille ?")

bot.run(os.getenv('api_key'))