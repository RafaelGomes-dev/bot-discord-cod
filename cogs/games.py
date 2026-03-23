import discord
from discord.ext import commands
import aiohttp
from bs4 import BeautifulSoup
import re

class Games(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def status(self, ctx):
        msg = await ctx.send("Consultando status dos servidores...")

        jogos = [
            {"nome": "Call of Duty: Warzone", "url": "https://downdetector.com.br/status/call-of-duty-warzone/"},
            {"nome": "Call of Duty: Black Ops 6", "url": "https://downdetector.com.br/status/call-of-duty/"},
        ]

        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept-Language': 'pt-BR,pt;q=0.9',
        }

        embed = discord.Embed(
            title="Status Servidores COD",
            description="Baseado em relatos de jogadores em tempo real",
            color=0x3498db
        )

        tem_problema = False

        try:
            async with aiohttp.ClientSession() as session:
                for jogo in jogos:
                    async with session.get(jogo["url"], headers=headers, timeout=aiohttp.ClientTimeout(total=15)) as response:
                        html = await response.text()
                        soup = BeautifulSoup(html, 'html.parser')

                        # Debug: mostra todas as classes encontradas no terminal
                        print(f"\n=== {jogo['nome']} ===")
                        for tag in soup.find_all(True):
                            classes = tag.get('class', [])
                            texto = tag.get_text(strip=True)
                            if classes and texto and len(texto) < 50:
                                print(f"  [{' '.join(classes)}] → {texto}")

                        # Tenta pegar o número de relatos por qualquer meio
                        numero = None
                        status_texto = "desconhecido"

                        # Procura por números grandes no HTML que indiquem relatos
                        numeros = re.findall(r'"count":(\d+)', html)
                        if numeros:
                            numero = max(int(n) for n in numeros)

                        # Procura palavras de status no HTML
                        html_lower = html.lower()
                        if "interrupção" in html_lower or "problemas" in html_lower:
                            status_texto = "Problemas detectados"
                            emoji = "🔴"
                            tem_problema = True
                        elif numero and numero > 100:
                            status_texto = f"{numero} relatos agora"
                            emoji = "🟡"
                            tem_problema = True
                        else:
                            status_texto = "Funcionando normalmente"
                            emoji = "🟢"

                        embed.add_field(
                            name=f"{emoji} {jogo['nome']}",
                            value=f"{status_texto}\n🔗 [Ver detalhes]({jogo['url']})",
                            inline=False
                        )

            embed.color = 0xe74c3c if tem_problema else 0x2ecc71
            embed.set_footer(text="Fonte: DownDetector | Atualizado agora")
            await msg.delete()
            await ctx.send(embed=embed)

        except Exception as e:
            print(f"[ERRO status] {type(e).__name__}: {e}")
            embed = discord.Embed(
                title="⚠️ Erro ao consultar status",
                description=(
                    "Não consegui verificar automaticamente. Acesse manualmente:\n\n"
                    "[Warzone - DownDetector](https://downdetector.com.br/status/call-of-duty-warzone/)\n"
                    "[Black Ops 6 - DownDetector](https://downdetector.com.br/status/call-of-duty/)\n"
                    "[Status Oficial Activision](https://support.activision.com/onlineservices)"
                ),
                color=0xf1c40f
            )
            await msg.delete()
            await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Games(bot))