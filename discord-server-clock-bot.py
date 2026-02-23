import discord
from discord.ext import tasks, commands
from datetime import datetime
import pytz

# --- AYARLAR ---
TOKEN = 'Token here'
GUILD_ID = 1347945129624866949 # Server ID
SERVER_BASE_NAME = "Your server name" # 

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@tasks.loop(minutes=1) 
async def update_server_name():
    guild = bot.get_guild(GUILD_ID)
    if guild:
        
        utc_now = datetime.now(pytz.utc).strftime("%H:%M")
        new_name = f"Your server name [{utc_now} UTC]" 
        
        try:
            await guild.edit(name=new_name)
            print(f"Congrats! New Name: {new_name}")

        except discord.errors.Forbidden:
            print("Error: Bot's don't have a Administartion perms. ")

        except discord.errors.HTTPException as e:
            print(f"Discord speed limit is set accordingly (Rate Limit). We're waiting for the next minute... Error:{e.status}")

@bot.event
async def on_ready():
    print(f'System Active: logged in as {bot.user} ')
    if not update_server_name.is_running():
        update_server_name.start()

bot.run('Token here')