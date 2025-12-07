import asyncio
import os
import pathlib
from telegram import Update, ForceReply, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Application,ApplicationBuilder, CommandHandler,Updater,CallbackContext,ContextTypes
from controller.findController import work
from language.language import options;
from logic.youtube import findByName, getsByID;
from logic.download import download_music
from language.language import getlanguage
#crea los botones para la eleccion de idiomas
async def play(update:Update,context: ContextTypes.DEFAULT_TYPE) -> None:
    userID = update.effective_user.id;
    language = getlanguage(userID);
    kb =[]
    for key,values in options().items():
        kb.append([InlineKeyboardButton(values,callback_data=f'lang:{key}')]);
    await update.message.reply_text(language['select'], reply_markup=InlineKeyboardMarkup(kb))
#busca la url enviada y si no coincide la busca como cancion y despliega una serie de botones
async def find(update:Update,context: ContextTypes.DEFAULT_TYPE)-> None:
    resp = " ".join(context.args) if context.args else ""
    userID = update.effective_user.id
    language = getlanguage(userID);
    if(resp.strip() == ""):
        await update.message.reply_text(language['errors']['empty'])
        return
    resq = getsByID([resp])
    if len(resq) > 0:
        print(resq[0]['id'])
        msg = await update.effective_message.reply_text(language['afterCommands']['loading'])
        stop = asyncio.Event()
    
        spin_task =  context.application.create_task(work(stop,msg,language))
        await asyncio.to_thread(download_music, resq[0]['url'])
        stop.set(); await spin_task
        await msg.edit_text(language['afterCommands']['finish download']);
        currentMusic = pathlib.Path('./src/music',resq[0]['id']+'.mp3');
        
        await msg.edit_text(language['afterCommands']['wait']);
        await context.bot.send_audio(
        chat_id=update.effective_chat.id,
        audio=open(currentMusic,"rb"),
        title=resq[0]['title'],
        performer=resq[0]['channel'])
        await update.message.reply_text(language['afterCommands']['send']);
        
        print(currentMusic)
        os.remove(currentMusic);
        return;
        
    finder = findByName(resp);
    if(len(finder) == 0):
        await update.message.reply_text(language['errors']['not found'])#texto en json
        return
    context.chat_data["finder_items"] = finder
    kb = []
    for key in finder:
        kb.append([InlineKeyboardButton(key['title'],callback_data=f"find:{key['url']}")]);
    await update.message.reply_text(language['select song'], reply_markup=InlineKeyboardMarkup(kb));
        

