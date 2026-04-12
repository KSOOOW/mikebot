import discord
import os
from dotenv import load_dotenv

from keep_alive import keep_alive

load_dotenv()

print("Lancement du bot...")

intents = discord.Intents.all()
bot = discord.Client(intents=intents)

# 📌 CONFIGURATION
CHANNEL_ID = 1492889426093805688

ROLES = {
    "👀": 1380097739425189899,  # Observateur
    "🔧": 1492891212146016387,  # Dev / Staff
    "🏆": 1492891193695141961   # Elite / Gamer
}

MESSAGE_ID = 1492897039296761996


# 🚀 BOT READY
@bot.event
async def on_ready():
    print(f"Connecté en tant que {bot.user}")

# 🎉 Rôle automatique à l'arrivée
AUTO_ROLE_ID = 123456789012345678  # ← mets l'ID du rôle ici

@bot.event
async def on_member_join(member):
    role = member.guild.get_role(AUTO_ROLE_ID)

    if role:
        await member.add_roles(role)
        print(f"{member.name} a reçu le rôle automatique")

# 💬 COMMANDES TEXTE
@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if message.content == "Miaou":
        await message.channel.send("Miou miou my friend")

    elif message.content.lower() == "wouf":
        await message.channel.send("What do you mean ?")

    elif message.content.lower() == "orion":
        await message.channel.send("Quoi le neuille ?")


# ➕ Ajouter rôle
@bot.event
async def on_raw_reaction_add(payload):
    if payload.message_id != MESSAGE_ID:
        return

    guild = bot.get_guild(payload.guild_id)

    member = guild.get_member(payload.user_id)
    if member is None:
        member = await guild.fetch_member(payload.user_id)

    if member.bot:
        return

    emoji = str(payload.emoji)

    if emoji in ROLES:
        role = guild.get_role(ROLES[emoji])
        if role and role not in member.roles:
            await member.add_roles(role)


# ➖ Retirer rôle
@bot.event
async def on_raw_reaction_remove(payload):
    if payload.message_id != MESSAGE_ID:
        return

    guild = bot.get_guild(payload.guild_id)

    member = guild.get_member(payload.user_id)
    if member is None:
        member = await guild.fetch_member(payload.user_id)

    emoji = str(payload.emoji)

    if emoji in ROLES:
        role = guild.get_role(ROLES[emoji])
        if role and role in member.roles:
            await member.remove_roles(role)


keep_alive()
bot.run(os.getenv('api_key'))