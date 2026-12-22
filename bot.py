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
        print("Context menu commands synced!")


client = SogBot()


@client.tree.context_menu(name="Sog this message")
async def sog_message(interaction: discord.Interaction, message: discord.Message):
    images = get_soggy_images()

    if not images:
        await interaction.response.send_message("No soggy cat images found in images.json!", ephemeral=True)
        return

    chosen_image = random.choice(images)

    # Create a clean embed with a water-blue sidebar color
    embed = discord.Embed(color=discord.Color.blue())

    if chosen_image.startswith(("http://", "https://")):
        # Attach web URL directly to the embed
        embed.set_image(url=chosen_image)
        await message.reply(embed=embed)
    else:
        # Reference the local file inside the embed using the attachment:// protocol
        filename = os.path.basename(chosen_image)
        file = discord.File(chosen_image, filename=filename)
        embed.set_image(url=f"attachment://{filename}")
        await message.reply(embed=embed, file=file)

    # Acknowledge the interaction privately
    await interaction.response.send_message("Message has been sogged.", ephemeral=True)


@client.event
async def on_ready():
    print(f"Logged in as {client.user} (ID: {client.user.id})")


if not TOKEN:
    raise ValueError("DISCORD_TOKEN not found! Make sure you created a .env file with DISCORD_TOKEN=your_token")

client.run(TOKEN)