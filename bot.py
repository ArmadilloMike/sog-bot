import json
import os
import random
import discord
from discord import app_commands
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
IMAGES_FILE = "images.json"


def get_soggy_images():
    """Reads the list of images fresh from images.json."""
    with open(IMAGES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


class SogBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()
        print("User-install context menu commands synced!")


client = SogBot()


# Enable User Install and allow usage in Servers, Bot DMs, and Private DMs/Group Chats
@client.tree.context_menu(name="Sog this message")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def sog_message(interaction: discord.Interaction, message: discord.Message):
    images = get_soggy_images()

    if not images:
        await interaction.response.send_message("No soggy cat images found in images.json!", ephemeral=True)
        return

    chosen_image = random.choice(images)

    # Create the embed and quote the targeted message so everyone sees what got sogged
    embed = discord.Embed(color=discord.Color.blue())
    if message.content:
        # Trim very long messages so the embed stays clean
        preview = message.content if len(message.content) <= 200 else message.content[:197] + "..."
        embed.description = f"> {preview}\n— {message.author.mention}"
    else:
        embed.description = f"Sogged a message from {message.author.mention}"

    if chosen_image.startswith(("http://", "https://")):
        embed.set_image(url=chosen_image)
        # Publicly responds to the interaction anywhere on Discord
        await interaction.response.send_message(embed=embed)
    else:
        filename = os.path.basename(chosen_image)
        file = discord.File(chosen_image, filename=filename)
        embed.set_image(url=f"attachment://{filename}")
        await interaction.response.send_message(embed=embed, file=file)


@client.event
async def on_ready():
    print(f"Logged in as {client.user} (ID: {client.user.id})")


if not TOKEN:
    raise ValueError("DISCORD_TOKEN not found! Make sure you created a .env file with DISCORD_TOKEN=your_token")

client.run(TOKEN)
