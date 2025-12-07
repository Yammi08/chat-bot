import json, pathlib
import logging
from config.DB import get, add,update
_info :json= {}
logger = logging.getLogger(__name__);
#carga los lenguajes que estan en locales y los guarda en una variable tipo json llamada _info
def load()->None:
    pathLocale = f"./src/locales"
    
    base = pathlib.Path(pathLocale);
    for p in base.glob("*.json"):
        name = p.name.split('.')[0];
        _info[name] = json.loads(p.read_text(encoding="utf-8"))
#carga las opciones posibles de idiomas y se las muestra al usuario cuando ejecuta el comando start
def options()->dict:
    resq = dict();
    if len(_info) == 0:
        logger.warning("no se ha inicializado el arreglo");
        return resq;
    for items in _info:
       resq[items] = (_info.get(items).get('language'));
    return resq;


#al seleccionar alguno de los idiomas le envias a la base de datos el id de ese usario, lenguaje que eligio para cuando 
#use el get aparezca el lenguaje seleccionado
def select(language:str,user:int)->bool:
    if(_info.get(language) == None):
        logger.warning("el idioma no se a inicializado debido a que no existe")
        return False;
    if(get(user) == None):
        add(user,language);
    else:
        update(user,language);
    return True;
#segun el usuario enviado se pasara el idioma que eligio y segun este se enviara el json con todo lo relacionado a ese idioma
def getlanguage(user:int)->json:
    usId = get(user);
    if(usId == None):
        logger.warning("el idioma no se a inicializado")
        select("en",user);
        usId = get(user);
    return _info[usId[1].strip()];

