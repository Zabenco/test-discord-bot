
import discord
from discord.ext import commands
import requests
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='/', intents=intents)

@bot.command()
async def hello(ctx):
	url = 'https://zyde9hpnhg.execute-api.us-east-2.amazonaws.com/default/hello'
	try:
		response = requests.get(url)
		response.raise_for_status()
		message = response.text
	except Exception as e:
		message = f"Error fetching message: {e}"
	await ctx.send(message)

bot.run(TOKEN)
