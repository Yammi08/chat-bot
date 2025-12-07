from telegram import Update, ForceReply, InlineKeyboardMarkup, InlineKeyboardButton,BotCommand
from telegram.ext import Updater, CommandHandler, MessageHandler, CallbackContext,Application,ContextTypes, filters,CallbackQueryHandler

from controller.Controller import Controller
from language.language import load,select;
from model.help import helpCommand
from model.menuStart import play,find;
from controller.languageController import languageController;

from config.DB import ping
from telegram.request import HTTPXRequest
from telegram.ext import Application
from jproperties import Properties
import logging
#configura el bot, extrallendo las variables de app-config y el logging
p = Properties()
with open("app-config.properties", "rb") as f:
    p.load(f, "utf-8")
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger  = logging.getLogger(__name__);
load();


async def post_init(app: Application):
    # Menú global
    await app.bot.set_my_commands([
        BotCommand("start", "start bot"),
        BotCommand("help",  "help with commands"),
        BotCommand("search","search a song")
    ])

def main()->None:
    
    api_token = p.get("API_HASH").data;
    ping();
    request = HTTPXRequest(
    connect_timeout=20.0,   # conexión
    read_timeout=180.0,     # espera de respuesta (subida/descarga)
    write_timeout=180.0,    # escritura (subida)
    pool_timeout=10.0       
    )
    app = Application.builder().token(api_token).request(request).post_init(post_init).build()
    app.add_handler(CommandHandler("start", play))
    app.add_handler(CallbackQueryHandler(Controller))
    app.add_handler(CommandHandler("help", helpCommand))
    app.add_handler(CommandHandler("search",find))
    app.run_polling()
    

if __name__ == '__main__':
    main();

