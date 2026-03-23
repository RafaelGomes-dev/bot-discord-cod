import discord
from discord.ext import commands
from discord.ext import tasks
import aiohttp
from bs4 import BeautifulSoup
import re

CANAL_NOTIFICACOES_ID = 1485691383787421942

class Automacoes(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.status_anterior = None
        self.verificar_servidores.start()

    def cog_unload(self):
        self.verificar_servidores.cancel()

    @tasks.loop(minutes=1)
    async def verificar_servidores(self):
        url = "https://downdetector.com.br/status/call-of-duty-warzone/"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept-Language': 'pt-BR,pt;q=0.9',
        }
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=headers, timeout=aiohttp.ClientTimeout(total=15)) as response:
                    html = await response.text()
                    numeros = re.findall(r'"count":(\d+)', html)
                    numero = max(int(n) for n in numeros) if numeros else 0
                    html_lower = html.lower()

                    if "interrupção" in html_lower or numero > 100:
                        status_atual = "problema"
                    else:
                        status_atual = "online"

                    # Só notifica se o status MUDOU
                    if self.status_anterior is not None and self.status_anterior != status_atual:
                        canal = self.bot.get_channel(CANAL_NOTIFICACOES_ID)
                        if canal:
                            if status_atual == "problema":
                                embed = discord.Embed(
                                    title="Servidores do COD com problemas!",
                                    description=f"Foram detectados **{numero} relatos** de problemas.\n🔗 [Ver no DownDetector]({url})",
                                    color=0xe74c3c
                                )
                            else:
                                embed = discord.Embed(
                                    title="Servidores do COD voltaram ao normal!",
                                    description="Os servidores parecem estar estáveis novamente.",
                                    color=0x2ecc71
                                )
                            await canal.send(embed=embed)

                    self.status_anterior = status_atual

        except Exception as e:
            print(f"[ERRO automacao] {e}")

    @verificar_servidores.before_loop
    async def before_verificar(self):
        await self.bot.wait_until_ready()


async def setup(bot):
    await bot.add_cog(Automacoes(bot))