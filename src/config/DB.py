import sqlite3;
from sqlite3 import Connection, Cursor
from jproperties import Properties
import logging

p = Properties()
with open("app-config.properties", "rb") as f:
    p.load(f, "utf-8")
url = p.get('DB_URL').data
#se hara un ping a la base de datos para confirmar que esta existe en caso de que no enviara un error al logging
def ping()->None:
    try:
        connection : Connection = sqlite3.connect(url,uri=True, timeout=2.0)
        connection.execute("SELECT 1").fetchone()          # ping
        ok = connection.execute("PRAGMA quick_check(1)").fetchone()[0]  # "ok" o error
        connection.close()
        logging.debug('connection succesfully')
        print('connection succesfully');
    except sqlite3.OperationalError as e:
        logging.error('Error with data base');
        logging.error('Error:',e);
        print("error");
#añade un usuario con el idioma seleccionado a la base de datos
def add(userID:int,userLanguage:str)->None:
    try:
        with sqlite3.connect(url,uri=True) as connection:
            rows=[{"u":userLanguage,"i":userID}]
            connection.executemany(
            "INSERT INTO `User`(`userLanguage`,`userID`,`isDelete`) VALUES(:u,:i,False)",
            rows)
            logging.info('se añadio:',userID,'con el lenguaje',userLanguage);
    except sqlite3.OperationalError as e:
        logging.error('Error',e)
        print('error');
#actualiza el lenguaje del usuario
def update(userID:int,userLanguage:str)->None:
    try:
        with sqlite3.connect(url,uri=True) as connection:
            rows=[{"u":userLanguage,"i":userID}]
            connection.executemany('UPDATE User SET userLanguage = :u where userID = :i AND isDelete = 0',rows)
    except sqlite3.OperationalError as e:
        logging.error('Error',e)
        print('error');
#busca al usuario y el lenguaje que selecciono
def get(userID:int):
    resq = None;
    try:

        with sqlite3.connect(url,uri=True) as connection:
            resq = connection.execute(
            "SELECT * FROM User WHERE userID = ? AND isDelete = 0",
            (userID,)).fetchone()

    except sqlite3.OperationalError as e:
        logging.error('Error',e)
        print('error');
    return resq;
#cambia el estado de el usuario de isDelete false a true (NO SE USA EN NINGUNA PARTE)
def delete(userID:int)->None:
    try:
        with sqlite3.connect(url,uri=True) as connection:
            connection.execute('UPDATE `User` SET `isDelete` = True where `userID` = ?',(userID,))
    except sqlite3.OperationalError as e:
        logging.error('Error',e)
        print('error');
