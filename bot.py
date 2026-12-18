import os
import discord

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL_ID = 1504912542965698580

class MyBot(discord.Client):
    async def on_ready(self):
        print(f"Bot aktif: {self.user}")

        channel = self.get_channel(CHANNEL_ID)

        if channel is None:
            channel = await self.fetch_channel(CHANNEL_ID)

        if not isinstance(channel, discord.VoiceChannel):
            print("Ses kanalı bulunamadı!")
            return

        if not self.voice_clients:
            await channel.connect(self_deaf=True)
            print("Ses kanalına bağlandı!")

intents = discord.Intents.default()
bot = MyBot(intents=intents)
bot.run(TOKEN)
