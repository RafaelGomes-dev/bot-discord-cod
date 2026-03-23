import discord
import os
import asyncio
from discord.ext import commands
from dotenv import load_dotenv
from database import init_db

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.all()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

async def load_extensions():
    for filename in os.listdir('./cogs'):
        if filename.endswith('.py'):
            await bot.load_extension(f'cogs.{filename[:-3]}')

@bot.event
async def on_ready():
    init_db()
    print("Bot inicializado com sucesso!")

@bot.event
async def on_member_join(member):
    idCanal = 1483949059415867424
    canal = bot.get_channel(idCanal)
    if canal:
        embed = discord.Embed(
            title="Bem-vindo ao servidor!",
            description=f"Salve {member.mention}! Chegou mais um viciado em COD!",
            color=0x3498db
        )
        embed.set_thumbnail(url=member.avatar.url if member.avatar else member.default_avatar.url)
        embed.add_field(name="Dica:", value="Digite '!comandos' para ver o que eu posso fazer por você!", inline=False)
        embed.set_footer(text=f"Agora somos {member.guild.member_count} membros!")
        await canal.send(embed=embed)

@bot.command()
async def comandos(ctx):
    embed = discord.Embed(
        title="Painel de Comandos",
        description="Tudo que eu sei fazer:",
        color=0x3498db
    )
    embed.add_field(name="COD", value=(
        "`!status` — Status dos servidores\n"
        "`!meta` — Meta atual de armas\n"
        "`!ranked` — Dicas pro ranked\n"
        "`!mapa` — Mapa em destaque\n"
        "`!patch` — Último patch"
    ), inline=False)
    embed.add_field(name="Ranking", value=(
        "`!registrar <nick> <kd> <wins>` — Registra seu perfil\n"
        "`!kd @jogador` — Ver perfil de alguém\n"
        "`!top` — Top 10 do servidor"
    ), inline=False)
    embed.add_field(name="Servidor", value=(
        "`!sorteio` ou `!sorteio @cargo` — Sorteia um membro\n"
        "`!enquete \"Pergunta\" \"Op1\" \"Op2\"` — Cria enquete\n"
        "`!aviso <texto>` — Envia aviso (admin)\n"
        "`!limpar <n>` — Apaga mensagens"
    ), inline=False)
    embed.add_field(name="Diversão", value=(
        "`!dado` ou `!dado <lados>` — Rola um dado\n"
        "`!duelo @jogador` — Duelo aleatório\n"
        "`!frase` — Frase aleatória de COD"
    ), inline=False)
    embed.add_field(name="Utilitários", value=(
        "`!ping` — Latência do bot"
    ), inline=False)
    embed.set_footer(text="Desenvolvido por RafaelDEV | v2.0")
    await ctx.send(embed=embed)

async def main():
    async with bot:
        await load_extensions()
        await bot.start(TOKEN)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"ERRO: {e}")
        input("Pressione Enter para fechar...")
