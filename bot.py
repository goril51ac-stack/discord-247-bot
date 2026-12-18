import os
import discord
import traceback

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = 1583536156153225417

if not TOKEN:
    raise RuntimeError("BOT_TOKEN bulunamadı!")

class MyBot(discord.Client):
    async def on_ready(self):
        print(f"Bot aktif: {self.user}")

        try:
            channel = await self.fetch_channel(CHANNEL_ID)

            if not isinstance(channel, discord.VoiceChannel):
                print("Bu bir ses kanalı değil!")
                return

            if self.voice_clients:
                print("Bot zaten ses kanalında!")
                return

            await channel.connect(
                timeout=60,
                reconnect=True,
                self_deaf=True
            )

            print("Ses kanalına bağlandı!")

        except Exception:
            traceback.print_exc()

intents = discord.Intents.default()
bot = MyBot(intents=intents)
bot.run(TOKEN)
