import discord
from discord.ext import commands
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum.Sana kirliliği önlemek için bilgiler vereceğim!(Komut  listesini görmek için !komut yaz)')
    
@bot.command()
async def komut(ctx):
    await ctx.send(f'Komut listesi:geridonusum - gdliste - kirlilik - görev')

@bot.command()
async def geridonusum(ctx):
    await ctx.send(f'Geri dönüşüm kullanım dışı kalan atık malzemelerin çeşitli fiziksel veya kimyasal işlemlerden geçirilerek, yeniden hammadde olarak üretim süreçlerine kazandırılmasıdır.')

@bot.command()
async def gdliste(ctx):
    await ctx.send(f'kağıt/karton, plastik, cam, metal ve pil atıklar geri dönüştürülebilir')

@bot.command()
async def kirlilik(ctx):
    await ctx.send(f' kirlilik doğanın doğal dengesini bozan, çevreye ve canlı sağlığına zarar veren yabancı maddelerin hava, su veya toprağa karışması durumudur.')

@bot.command()
async def görev(ctx):
    await ctx.send(f''' Kirliliği önlemek için yapmanız gereken görevler: Daha Az Tüketin = 10 puan Yerel Olarak Satın Alın = 5 puan Organik Gübre Kullanın = 15 puan Daha Az Kimyasal Kullanın = 10 puan Tek Kullanımlık Yerine Yeniden Kullanılabiliri Seçin = 20 puan Yürüyüş Yapın, Bisiklete Binin veya Araba Paylaşın = 10 puan Daha Az Su Kullanın = 20 puan Elektrik Tasarrufu Yapın = 20 puan''')
bot.run("Token Girin")
