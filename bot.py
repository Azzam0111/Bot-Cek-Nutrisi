import discord
from discord.ext import commands
from model import get_class

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_path = f"./{attachment.filename}"
            await attachment.save(file_path)
            await ctx.send("Sedang menganalisis nutrisi makananmu... ⏳ ")

            try:
                hasil = get_class(
                    model_path="./keras_model.h5",
                    labels_path="./labels.txt",
                    image_path=file_path
                )
                await ctx.send(hasil)
            except Exception:
                await ctx.send("Gagal memproses file! Pastikan kamu mengirim gambar (JPG/PNG) yang valid ya.")
    else:
        await ctx.send("Anda lupa menaruh gambar😆")


bot.run("TOKEN")  # Ganti dengan token bot Discord
