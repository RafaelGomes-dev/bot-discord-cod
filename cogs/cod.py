import discord
from discord.ext import commands
import aiohttp
from bs4 import BeautifulSoup
import random

MAPAS_WARZONE = [
    {"nome": "Urzikstan", "descricao": "Mapa principal da Season atual, ambientação urbana e rural."},
    {"nome": "Rebirth Island", "descricao": "Mapa compacto, ótimo pra jogar em squad de forma rápida."},
    {"nome": "Fortune's Keep", "descricao": "Mapa médio com muita verticalidade e áreas fechadas."},
]

DICAS_RANKED = [
    "Foque em posicionamento antes de fights desnecessários.",
    "Use supressor sempre — não aparecer no mapa é vantagem enorme.",
    "Nunca entre em fight sem colete completo se puder evitar.",
    "Veículo = alvo fácil. Saia antes de chegar na zona quente.",
    "Comunicação com a squad é mais importante que mira.",
    "Priorize comprar Loadout Drop no início — define o jogo.",
    "Revive rápido vale mais que um kill extra.",
    "Aprenda os roteiros dos círculos — antecipe o movimento.",
]

class Cod(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def ranked(self, ctx):
        embed = discord.Embed(
            title="Dicas para o Ranked",
            description="Sobe de rank com essas dicas:",
            color=0xe67e22
        )
        dicas = random.sample(DICAS_RANKED, 5)
        for dica in dicas:
            embed.add_field(name="\u200b", value=dica, inline=False)
        embed.set_footer(text="Use !ranked novamente para ver outras dicas!")
        await ctx.send(embed=embed)

    @commands.command()
    async def mapa(self, ctx):
        mapa = random.choice(MAPAS_WARZONE)
        embed = discord.Embed(
            title=f"Mapa em Destaque: {mapa['nome']}",
            description=mapa["descricao"],
            color=0x2ecc71
        )
        embed.add_field(
            name="Dica rápida",
            value="Estude o mapa em modo treinamento antes de entrar no ranked!",
            inline=False
        )
        embed.set_footer(text="Use !mapa novamente para ver outro mapa!")
        await ctx.send(embed=embed)

    @commands.command()
    async def patch(self, ctx):
        await ctx.send("Buscando notas do patch mais recente...")
        url = "https://www.callofduty.com/blog"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        }
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=headers, timeout=aiohttp.ClientTimeout(total=15)) as response:
                    html = await response.text()
                    soup = BeautifulSoup(html, 'html.parser')

                    posts = soup.find_all('a', href=True)
                    patch_links = [
                        p for p in posts
                        if any(palavra in p.get_text().lower() for palavra in ["update", "patch", "season", "fix"])
                    ]

                    if patch_links:
                        titulo = patch_links[0].get_text(strip=True)
                        link = "https://www.callofduty.com" + patch_links[0]['href'] if patch_links[0]['href'].startswith('/') else patch_links[0]['href']
                        embed = discord.Embed(
                            title="Último Patch COD",
                            description=f"[{titulo}]({link})",
                            color=0x3498db
                        )
                    else:
                        embed = discord.Embed(
                            title="Notas de Patch",
                            description="[Ver todas as atualizações](https://www.callofduty.com/blog)",
                            color=0x3498db
                        )
                    embed.set_footer(text="Fonte: callofduty.com/blog")
                    await ctx.send(embed=embed)

        except Exception as e:
            print(f"[ERRO patch] {e}")
            embed = discord.Embed(
                title="Notas de Patch",
                description="[Ver no site oficial](https://www.callofduty.com/blog)",
                color=0xf1c40f
            )
            await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Cod(bot))