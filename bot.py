import discord
from discord.ext import commands
import requests

# Inicializar el bot
intents = discord.Intents.default()
intents.message_content = True  # Para leer mensajes
bot = commands.Bot(command_prefix="!", intents=intents)

# Manejador de comando !start
@bot.command()
async def start(ctx):
    await ctx.send("¡Hola! Soy un bot que es un fan del reciclaje y el ahorro de recursos .")

#Comandos para tips de reciclaje
#Comandos para tips de ahorro de agua
#Comandos para tips de ahorro de energia

# Iniciar el bot
bot.run("YOUR_BOT_TOKEN")