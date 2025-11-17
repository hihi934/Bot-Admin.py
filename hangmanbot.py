import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Lấy token từ biến môi trường Render
bot_run = os.getenv("BOT_TOKEN")

# Load từ text3.txt
with open("text3.txt", "r", encoding="utf-8") as f:
    WORD_LIST = [line.strip().upper() for line in f if line.strip()]

print(f"Tổng số từ trong từ điển: {len(WORD_LIST)}")

def matches(pattern, word):
    if len(pattern) != len(word):
        return False
    for p, w in zip(pattern.upper(), word):
        if p != "X" and p != w:
            return False
    return True
@bot.command()
async def chat(ctx, *, message: str):
    """Bot lặp lại nội dung người dùng gửi"""
    await ctx.send(message)

@bot.command()
async def solve(ctx, pattern: str):
    pattern = pattern.upper()
    matches_list = [w for w in WORD_LIST if matches(pattern, w)]

    if not matches_list:
        await ctx.send("❌ Không tìm thấy từ phù hợp!")
    else:
        await ctx.send(f"🔎 Kết quả: **{', '.join(matches_list)}**")

bot.run(bot_run)

