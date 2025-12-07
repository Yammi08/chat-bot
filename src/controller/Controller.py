
from telegram import Update
from telegram.ext import ContextTypes

from controller.findController import findController
from controller.languageController import languageController
from language.language import getlanguage

func = {
    'lang':languageController,
    'find':findController
}
#para la ejecucion de multiples botones se almaceno las acciones en un arreglo
#y se llamara usando ':' donde la parte izquierda indica el tipo de comando
async def Controller(update:Update,context: ContextTypes.DEFAULT_TYPE)->None:
    call = update.callback_query;
    type_command = call.data.split(':')[0]
    await func[type_command](update,context);
    