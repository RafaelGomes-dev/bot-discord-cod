import discord
from discord.ext import commands

class Meta(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def meta(self, ctx):
        embed = discord.Embed(
            title="Meta Atual — COD / Warzone",
            description="As melhores armas e loadouts do momento:",
            color=0xe67e22
        )

        embed.add_field(
            name="Krig C — Assault Rifle (S Tier)",
            value=(
                "A melhor AR do momento com dano a média distância e mobilidade excelente.\n"
                "```\n"
                "Cano:     Reforçado\n"
                "Boca:     Compensador\n"
                "Mira:     Axial Arms 3x\n"
                "Subcanão: Field Agent Grip\n"
                "Pente:    45 Balas\n"
                "```"
            ),
            inline=False
        )

        embed.add_field(
            name="CR-56 AMAX — Assault Rifle (S Tier)",
            value=(
                "Dano brutal até médias distâncias com recuo controlável.\n"
                "```\n"
                "Cano:     Task Force 13.5\n"
                "Boca:     Agency Suppressor\n"
                "Mira:     Axial Arms 3x\n"
                "Subcanão: Field Agent Grip\n"
                "Pente:    45 Balas\n"
                "```"
            ),
            inline=False
        )

        embed.add_field(
            name="PP-919 — SMG (S Tier)",
            value=(
                "Melhor SMG para close range, altíssima cadência e mobilidade.\n"
                "```\n"
                "Cano:    Reforçado\n"
                "Boca:    Compensador\n"
                "Mira:    Kepler Microflex\n"
                "Coronha: Balanceada\n"
                "Pente:   Extended Mag II\n"
                "```"
            ),
            inline=False
        )

        embed.add_field(
            name="HDR — Sniper (S Tier)",
            value=(
                "Melhor sniper do jogo no momento, alcance infinito e ótima velocidade de bala.\n"
                "```\n"
                "Cano:    26.9 HDR Pro\n"
                "Boca:    Monolithic Suppressor\n"
                "Mira:    Variable Zoom Scope\n"
                "Subcanão: FTAC Sport Comb\n"
                "Grip:    L.T. Sling Grip\n"
                "```"
            ),
            inline=False
        )

        embed.add_field(
            name="Dicas Gerais",
            value=(
                "• AR + SMG = combo mais usado no meta atual\n"
                "• Sempre use Supressor pra não aparecer no mapa\n"
                "• Priorize pente maior em ARs pra não recarregar no meio do fight"
            ),
            inline=False
        )

        embed.set_footer(text="Meta atualizado — Season 2 2026")
        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Meta(bot))