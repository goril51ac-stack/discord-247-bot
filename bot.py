import os
import discord

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = 1583536156153225417

class MyBot(discord.Client):
    async def on_ready(self):
        print(f"Bot aktif: {self.user}")

        channel = await self.fetch_channel(CHANNEL_ID)

        if channel is None:
            print("Kanal bulunamadı!")
            return

        try:
            await channel.connect(
                self_deaf=True,
                timeout=60,
                reconnect=True
            )
            print("Ses kanalına bağlandı!")
        except Exception as e:
            print(f"Bağlantı hatası: {e}")

intents = discord.Intents.default()
bot = MyBot(intents=intents)
bot.run(TOKEN)
