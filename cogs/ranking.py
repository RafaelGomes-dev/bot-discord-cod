import discord
from discord.ext import commands
from database import get_connection

class Ranking(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def registrar(self, ctx, nick_cod: str, kd: str, wins: int):
        conn = get_connection()
        cursor = conn.cursor()

        try:
            kd_valor = float(kd.replace(",", "."))
        except ValueError:
            await ctx.send(" K/D inválido! Use números como `1.5` ou `1,5`")
            return

        cursor.execute("SELECT * FROM jogadores WHERE discord_id = ?", (str(ctx.author.id),))
        existente = cursor.fetchone()

        if existente:
            cursor.execute("""
                UPDATE jogadores SET nick_cod = ?, kd = ?, wins = ? WHERE discord_id = ?
            """, (nick_cod, kd_valor, wins, str(ctx.author.id)))
            msg = f"Perfil atualizado, **{ctx.author.name}**!"
        else:
            cursor.execute("""
                INSERT INTO jogadores (discord_id, nome, nick_cod, kd, wins)
                VALUES (?, ?, ?, ?, ?)
            """, (str(ctx.author.id), ctx.author.name, nick_cod, kd_valor, wins))
            msg = f"Perfil registrado, **{ctx.author.name}**!"

        conn.commit()
        conn.close()

        embed = discord.Embed(title="Perfil COD", description=msg, color=0x2ecc71)
        embed.add_field(name="Nick", value=nick_cod, inline=True)
        embed.add_field(name="K/D", value=str(kd_valor), inline=True)
        embed.add_field(name="Wins", value=str(wins), inline=True)
        embed.set_footer(text="Use !kd @jogador para ver o perfil de alguém")
        await ctx.send(embed=embed)

    @registrar.error
    async def registrar_error(self, ctx, error):
        await ctx.send("Uso correto: `!registrar SeuNickCOD 1.5 50`\n_(nick, K/D e número de wins)_")

    @commands.command()
    async def kd(self, ctx, membro: discord.Member = None):
        membro = membro or ctx.author
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM jogadores WHERE discord_id = ?", (str(membro.id),))
        jogador = cursor.fetchone()
        conn.close()

        if not jogador:
            await ctx.send(f"**{membro.name}** não tem perfil registrado. Use `!registrar`!")
            return

        embed = discord.Embed(
            title=f"Perfil de {membro.name}",
            color=0x3498db
        )
        embed.set_thumbnail(url=membro.avatar.url if membro.avatar else membro.default_avatar.url)
        embed.add_field(name="Nick COD", value=jogador["nick_cod"], inline=True)
        embed.add_field(name="K/D", value=str(jogador["kd"]), inline=True)
        embed.add_field(name="Wins", value=str(jogador["wins"]), inline=True)
        embed.set_footer(text="Registrado via Bot do Meta")
        await ctx.send(embed=embed)

    @commands.command()
    async def top(self, ctx):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM jogadores ORDER BY kd DESC LIMIT 10")
        jogadores = cursor.fetchall()
        conn.close()

        if not jogadores:
            await ctx.send("Nenhum jogador registrado ainda. Use `!registrar`!")
            return

        embed = discord.Embed(
            title="Top 10 — Ranking K/D",
            description="Os melhores jogadores do servidor:",
            color=0xf1c40f
        )

        medalhas = ["🥇", "🥈", "🥉"]
        for i, j in enumerate(jogadores):
            medalha = medalhas[i] if i < 3 else f"`#{i+1}`"
            embed.add_field(
                name=f"{medalha} {j['nome']}",
                value=f"Nick: **{j['nick_cod']}** | K/D: **{j['kd']}** | Wins: **{j['wins']}**",
                inline=False
            )

        embed.set_footer(text="Ranking atualizado em tempo real")
        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Ranking(bot))
