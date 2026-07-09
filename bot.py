import discord
from discord.ext import commands
import os

TOKEN = os.getenv("TOKEN")
VACATION_CHANNEL = 1524557505806467212

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.messages = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

last_request = None


@bot.event
async def on_ready():
    print(f"Бот запущен: {bot.user}")


@bot.event
async def on_message(message):

    global last_request

    if message.author.bot:
        return

    # чтобы команды работали
    await bot.process_commands(message)

    if message.channel.id != VACATION_CHANNEL:
        return

    # не считать команды заявками
    if message.content.startswith("!"):
        return

    embed = discord.Embed(
        title="📋 Заявка на отпуск",
        color=discord.Color.yellow()
    )

    embed.add_field(
        name="Пользователь",
        value=message.author.mention,
        inline=False
    )

    embed.add_field(
        name="Заявка",
        value=message.content,
        inline=False
    )

    await message.delete()

    msg = await message.channel.send(embed=embed)

    last_request = msg


@bot.command()
async def одобрить(ctx):

    global last_request

    # удаляем команду проверяющего
    try:
        await ctx.message.delete()
    except:
        pass

    if last_request is None:
        await ctx.send("❌ Нет заявки для обработки")
        return

    old_embed = last_request.embeds[0]

    embed = discord.Embed(
        title="📋 Заявка на отпуск",
        color=discord.Color.green()
    )

    for field in old_embed.fields:
        embed.add_field(
            name=field.name,
            value=field.value,
            inline=field.inline
        )

    embed.add_field(
        name="Статус",
        value=f"✅ Одобрена\nПроверил: {ctx.author.mention}",
        inline=False
    )

    await last_request.edit(embed=embed)



@bot.command()
async def отклонить(ctx):

    global last_request

    # удаляем команду проверяющего
    try:
        await ctx.message.delete()
    except:
        pass

    if last_request is None:
        await ctx.send("❌ Нет заявки для обработки")
        return

    old_embed = last_request.embeds[0]

    embed = discord.Embed(
        title="📋 Заявка на отпуск",
        color=discord.Color.red()
    )

    for field in old_embed.fields:
        embed.add_field(
            name=field.name,
            value=field.value,
            inline=field.inline
        )

    embed.add_field(
        name="Статус",
        value=f"❌ Отклонена\nПроверил: {ctx.author.mention}",
        inline=False
    )

    await last_request.edit(embed=embed)

bot.run(TOKEN)