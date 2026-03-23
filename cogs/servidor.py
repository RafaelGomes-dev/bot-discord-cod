import discord
from discord.ext import commands
import random
import asyncio

class Servidor(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def sorteio(self, ctx, cargo: discord.Role = None):
        if cargo:
            membros = [m for m in ctx.guild.members if cargo in m.roles and not m.bot]
        else:
            membros = [m for m in ctx.guild.members if not m.bot]

        if not membros:
            await ctx.send("Nenhum membro encontrado para o sorteio!")
            return

        embed = discord.Embed(title="Sorteando...", description="Escolhendo o vencedor...", color=0x9b59b6)
        msg = await ctx.send(embed=embed)
        await asyncio.sleep(2)

        vencedor = random.choice(membros)

        embed = discord.Embed(
            title="Resultado do Sorteio!",
            description=f"O vencedor é: **{vencedor.mention}**",
            color=0x2ecc71
        )
        embed.set_thumbnail(url=vencedor.avatar.url if vencedor.avatar else vencedor.default_avatar.url)
        if cargo:
            embed.set_footer(text=f"Sorteado entre membros com o cargo: {cargo.name}")
        await msg.edit(embed=embed)

    @commands.command()
    async def enquete(self, ctx, pergunta: str, *opcoes):
        if len(opcoes) < 2:
            await ctx.send("Uso: `!enquete \"Pergunta?\" \"Opção 1\" \"Opção 2\"`")
            return
        if len(opcoes) > 4:
            await ctx.send("Máximo de 4 opções por enquete!")
            return

        emojis = ["1️⃣", "2️⃣", "3️⃣", "4️⃣"]
        descricao = "\n".join(f"{emojis[i]} {op}" for i, op in enumerate(opcoes))

        embed = discord.Embed(
            title=f"📊 {pergunta}",
            description=descricao,
            color=0x3498db
        )
        embed.set_footer(text=f"Enquete criada por {ctx.author.name}")

        msg = await ctx.send(embed=embed)
        for i in range(len(opcoes)):
            await msg.add_reaction(emojis[i])

    @commands.command()
    @commands.has_permissions(administrator=True)
    async def aviso(self, ctx, *, mensagem: str):
        embed = discord.Embed(
            title="Aviso Importante!",
            description=mensagem,
            color=0xe74c3c
        )
        embed.set_footer(text=f"Aviso enviado por {ctx.author.name}")
        await ctx.message.delete()
        await ctx.send(embed=embed)

    @aviso.error
    async def aviso_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.send("Você precisa ser administrador para usar esse comando!")
        elif isinstance(error, commands.MissingRequiredArgument):
            await ctx.send("Uso: `!aviso Sua mensagem aqui`")


async def setup(bot):
    await bot.add_cog(Servidor(bot))