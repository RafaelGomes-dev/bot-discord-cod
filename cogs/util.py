import discord 
from discord.ext import commands

class Util(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def ping(self, ctx):
        latencia = round (self.bot.latency * 1000)
        await ctx.send(f"Pong! {latencia}ms")

    @commands.command()
    async def limpar(self, ctx, quantidade:int):
        if quantidade <= 0 or quantidade > 100:
            await ctx.send("Digite um numero entre 1 e 100. Ex: `!limpar 10`")
            return
        
        await ctx.channel.purge(limit=quantidade + 1)

        confirmacao = await ctx.send(f"{quantidade} mensagens deletadas!")
        await confirmacao.delete(delay=3)

    @limpar.error
    async def limpar_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            await ctx.send("Informe quantas mensagens deleter. Ex: `!limpar 10`")
        elif isinstance(error, commands.BadArgument):
            await ctx.send("Use apenas números. Ex: `!limpar 10`")

async def setup(bot):
    await bot.add_cog(Util(bot))