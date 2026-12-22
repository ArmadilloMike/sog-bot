# Sog Bot

A lightweight Discord bot that adds a **"Sog this message"** option to Discord's right-click context menu. When triggered, the bot replies directly to the selected message with a random soggy cat image inside a clean embed.

![Sog Bot Demo](https://cdn.hackclub.com/01a29ff1-d356-7d53-abe3-6c949f1293c8/image.png)

## Features
- **Right-Click Context Menu**: Works seamlessly via `Right-Click -> Apps -> Sog this message`.
- **Clean Discord Embeds**: Displays images inside a neat embed without raw URL clutter.
- **Hot-Reloading Image List**: Reads from `images.json` on every use—add or remove URLs and local files without restarting the bot.
- **Secure Token Storage**: Uses a `.env` file to keep your Discord bot token safe.

---

## Setup & Installation

### 1. Discord Developer Portal Setup
1. Go to the [Discord Developer Portal](https://discord.com) and create a **New Application**.
2. Go to the **Bot** tab, reset your token, and copy it.
3. Go to the **Installation** tab in the left sidebar:
   - Under **Installation Contexts**, enable **User Install** (and optionally **Guild Install**).
   - Under **Default Install Settings -> User Install**, select the **`applications.commands`** scope.
4. Copy the **Install Link** at the top of the page, open it in your browser, and click **Add to My Apps**.

### 2. Local Project Setup
1. **Clone or download** this repository to your computer.
2. **Install dependencies** (requires Python 3.8+):
   ```bash
   pip install -U discord.py python-dotenv
   ```
3. **Configure your token**: Create a `.env` file in the root folder and add your bot token:
   ```env
   DISCORD_TOKEN=your_actual_bot_token_here
   ```
4. **Add your images**: Open `images.json` and add direct image URLs or local filenames:
   ```json
   [
       "https://example.com",
       "local_soggy_cat.jpg"
   ]
   ```

### 3. Run the Bot
```bash
python bot.py
```

---

## Usage
1. Right-click any message in a channel your bot can access.
2. Hover over **Apps** and click **Sog this message**.
3. The bot will reply to the message with a random soggy cat!

![How to Use Context Menu](https://cdn.hackclub.com/01a29ff2-641d-7914-ad43-778c8f313f6b/image.png)