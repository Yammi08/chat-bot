import asyncio
import os
from telegram import Update
from telegram.ext import ContextTypes
from language.language import getlanguage
from logic.download import download_music

import pathlib;

import logging
logger  = logging.getLogger(__name__);
#ejecuta una animacion de carga mientras descarga la cancion y se la carga al usuario
async def work(stop,msg,language):
       sprCurrent = 0;
       msgSpr =['〜(￣▽￣〜)','(〜￣▽￣)〜'] 
       while not (stop.is_set()):
        await msg.edit_text(language['afterCommands']['loading']+' '+msgSpr[sprCurrent])
        await asyncio.sleep(0.5)
        sprCurrent= (sprCurrent +1)%len(msgSpr);
#busca en chat_data si se guardo un elemento en finder_items
#si es asi procede hacer la descarga el envio de la cancion y la finalizacion
async def findController(update:Update,context: ContextTypes.DEFAULT_TYPE)->None:
    userID = update.effective_user.id;
    language = getlanguage(userID);
    if(context.chat_data.get('finder_items') == None):
        logger.warning('chat context.chatdata esta vacio ', context.chat_data);
        await update.effective_message.reply_text(language['errors']['context error']);
        return;
    
    call = update.callback_query;
    data = call.data
    url = data[data.find(':')+1:]
    
    msg = await update.effective_message.reply_text(language['afterCommands']['loading'])
    stop = asyncio.Event()
    
    spin_task =  context.application.create_task(work(stop,msg,language))
    await asyncio.to_thread(download_music, url)
    stop.set(); await spin_task

    await msg.edit_text(language['afterCommands']['finish download']);
    print(context.chat_data);
    
    item = context.chat_data["finder_items"]
    
    itemCurrent= None;
    for song in item:
        if song['url'] == url:
            itemCurrent = song;
            logger.debug('cancion seleccionada', itemCurrent);
            break;
    
    pathCurrent = pathlib.Path('./src/music',itemCurrent['id']+'.mp3')
    await msg.edit_text(language['afterCommands']['wait']);
    await context.bot.send_audio(
        chat_id=update.effective_chat.id,
        audio=open(pathCurrent,"rb"),
        title=itemCurrent['title'],
        performer=itemCurrent['channel'],

    )
    logger.debug('se ha removido la cancion de la carpeta', pathCurrent);
    os.remove(pathCurrent);
    await update.effective_message.reply_text(language['afterCommands']['send']);
    
    
