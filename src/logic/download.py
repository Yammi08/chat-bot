from yt_dlp import YoutubeDL
from yt_dlp.utils import ExtractorError,DownloadError
import logging

from logic.youtube import videoIdFromUrl
logger  = logging.getLogger(__name__);
#descarga una cancion usando el url y usa ese url como id unico para guardarlo en la carpeta 
#si la cancion nose encuentra enviara al logger un error que el enlace no es correcto
#IMPORTANTE ESTA CANCION SERA POSTERIORMENTE ELIMINADA
def download_music(url:str):
    name = videoIdFromUrl(url)
    yt_opts ={
        'format':'bestaudio',
        'outtmpl':f'src/music/{name}.mp3',
        'merge_output_format':'mp3'
    }
    
    try:
        with YoutubeDL(yt_opts) as yt:
            yt.download(url)
    except ExtractorError or DownloadError as e:
        logger.warning('se detecto un enlace incorrecto o no deseado', e);