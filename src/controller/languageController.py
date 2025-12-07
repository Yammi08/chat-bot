from telegram.ext import Updater,ContextTypes
from telegram import Update
from language.language import select, getlanguage
import re
import logging
logger = logging.getLogger(__name__);
#lo que pasa al oprimir el boton del idioma y si un idioma no esta dentro de la seleccion envia un error
async def languageController(update:Update,context: ContextTypes.DEFAULT_TYPE)->None:
    call = update.callback_query;
    userID : int = update.effective_user.id
    await call.answer()
    
    context.user_data["lang"] = call.data;
    
    if not select(call.data.split(':')[1],userID):
        logger.error('el lenguaje seleccionado no es correcto', call.data);
        await call.edit_message_text(f'Error the language not found')
        return;
    await call.edit_message_text(getlanguage(userID)["selection"])