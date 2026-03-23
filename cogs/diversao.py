import discord
from discord.ext import commands
from database import get_connection
import random

FRASES_COD = [
    "O último a ficar de pé vence. Simples assim.",
    "Não existe segunda chance num headshot.",
    "Warzone não é pra fraco. Mas você voltou, então tá valendo.",
    "Cada derrota é só um respawn mental.",
    "Se você ouviu o tiro, já era tarde demais.",
    "Munição acaba. Determinação não.",
    "O gulag é só um aquecimento.",
    "Cai no gulag, sobe melhor.",
    "Supressor no cano, fantasma no perk. Invisível.",
    "Drop Pochinok? Respeito. Drop capital? Coragem.",
]

class Diversao(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def dado(self, ctx, lados: int = 6):
        if lados < 2 or lados > 100:
            await ctx.send("O dado deve ter entre 2 e 100 lados!")
            return
        resultado = random.randint(1, lados)
        embed = discord.Embed(
            title="Dado Rolado!",
            description=f"Você tirou **{resultado}** (d{lados})",
            color=0x9b59b6
        )
        await ctx.send(embed=embed)

    @commands.command()
    async def duelo(self, ctx, adversario: discord.Member):
        if adversario == ctx.author:
            await ctx.send("Você não pode duelar contra si mesmo!")
            return
        if adversario.bot:
            await ctx.send("Você não pode duelar contra um bot!")
            return

        participantes = [ctx.author, adversario]
        vencedor = random.choice(participantes)
        perdedor = [p for p in participantes if p != vencedor][0]

        cenarios = [
            f"**{vencedor.name}** sacou mais rápido e eliminou **{perdedor.name}** com um headshot!",
            f"**{vencedor.name}** jogou uma granada certeira e **{perdedor.name}** não teve chance!",
            f"**{vencedor.name}** usou o sniper e eliminou **{perdedor.name}** de 500m de distância!",
            f"**{vencedor.name}** rush de faca em **{perdedor.name}** e venceu no estilo!",
            f"**{vencedor.name}** chamou o killstreak e varreu **{perdedor.name}** do mapa!",
        ]

        embed = discord.Embed(
            title="Resultado do Duelo!",
            description=random.choice(cenarios),
            color=0xe74c3c
        )
        embed.add_field(name="Vencedor", value=vencedor.mention, inline=True)
        embed.add_field(name="Eliminado", value=perdedor.mention, inline=True)

        # Salva o duelo no banco
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO duelos (desafiante, desafiado, vencedor)
            VALUES (?, ?, ?)
        """, (str(ctx.author.id), str(adversario.id), str(vencedor.id)))
        conn.commit()
        conn.close()

        await ctx.send(embed=embed)

    @duelo.error
    async def duelo_error(self, ctx, error):
        await ctx.send("Uso: `!duelo @jogador`")

    @commands.command()
    async def frase(self, ctx):
        embed = discord.Embed(
            title="Frase do COD",
            description=f"*\"{random.choice(FRASES_COD)}\"*",
            color=0x1abc9c
        )
        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Diversao(bot))