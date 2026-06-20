

import discord
from discord import app_commands
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()  # Carrega o .env

class MeuPrimeiroBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.all()
        super().__init__(
            command_prefix="$",
            intents=intents
        )
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

    async def on_ready(self):
        print(f"O Bot {self.user} foi ligado com sucesso.")


bot = MeuPrimeiroBot()

# ================= SEUS COMANDOS SLASH =================
@bot.tree.command(name="olá-mundo", description="Primeiro comando do Bot")
async def olamundo(interaction: discord.Interaction):
    await interaction.response.send_message(f"Olá {interaction.user.mention}!")

@bot.tree.command(name="soma", description="Some dois números distintos")
@app_commands.describe(
    numero1="Primeiro numero a somar",
    numero2="Segundo número a somar"
)
async def soma(interaction: discord.Interaction, numero1: int, numero2: int):
    numero_somado = numero1 + numero2
    await interaction.response.send_message(f"O numero somado é {numero_somado}.", ephemeral=True)


# ================= IMPORTAR O SISTEMA DE IA =================
from ia import gerar_resposta


# ================= IMPORTAR O SISTEMA DE IA =================
from ia import gerar_resposta


# ================= EVENTO DE MENSAGENS =================
@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if message.content.startswith('/'):
        return

    texto = message.content.strip()
    if not texto:
        return

    async with message.channel.typing():
        await asyncio.sleep(1.2)

    resposta = await gerar_resposta(texto, message.author.id)

    if resposta:
        await message.reply(resposta)


# ================= RODAR O BOT =================
if __name__ == "__main__":
    TOKEN = os.getenv("DISCORD_TOKEN")
    if not TOKEN:
        print("❌ ERRO: DISCORD_TOKEN não encontrado no .env")
        print("Crie um arquivo .env com DISCORD_TOKEN=seu_token_aqui")
    else:
        bot.run(TOKEN)
