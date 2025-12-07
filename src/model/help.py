

from telegram import Update
from telegram.ext import ContextTypes

from language.language import getlanguage
#muestra los comandos al usar /help
async def helpCommand(update:Update, context: ContextTypes.DEFAULT_TYPE)-> None:
    userID = update.effective_user.id
    dialogs = getlanguage(userID)["commands"];
    await update.message.reply_text(( f"{dialogs["description"]}\n"+
                                    f"/help {dialogs["help"]}\n"+
                                    f"/search {dialogs["search"]}\n"))