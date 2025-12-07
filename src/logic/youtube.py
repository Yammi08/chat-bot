import urllib.parse, urllib.request, json, re
from jproperties import Properties
from urllib.parse import urlparse, parse_qs
p = Properties()
import logging
logger  = logging.getLogger(__name__);

with open("app-config.properties", "rb") as f:
    p.load(f, "utf-8")
#convierte de formato iso (usado normalmente en yotube) a segundos
def iso_to_secs(s):
    m = re.fullmatch(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s)
    h = int(m.group(1) or 0); m_ = int(m.group(2) or 0); s_ = int(m.group(3) or 0)
    return h*3600 + m_*60 + s_
#valida que el video sirva para la descarga y envia su id en caso de que si
def videoIdFromUrl(u: str) -> str | None:
    p = urlparse(u)
    host = p.netloc.lower()
    
    # youtu.be/VIDEOID
    if host == "youtu.be":
        vid = p.path[1:]
        return vid
    # youtube.com/*
    if any(host.endswith(h) for h in ("youtube.com","youtube-nocookie.com")):
        if p.path == "/watch":
            v = parse_qs(p.query).get("v", [None])[0]
            return v
        m =  p.path
        if m: return m.group(2)
    
    return None
#de una lista de urls de youtube extrae su codigo lo busca en el api de google rectifica que no duren mas de 15 min
#y los vuelve a enviar como lista
def getsByID(urls:list)->list:  
  API_KEY = p.get('API_YOUTUBE').data;
  resqIdsUrls = '';
  for it in urls:
    idsUrls = videoIdFromUrl(it)
    if idsUrls != None:
        resqIdsUrls+=idsUrls+','
        break;
    resqIdsUrls+=it+',';
  resqIdsUrls= resqIdsUrls[:-1];
  
  params = {
    "part": "snippet,contentDetails",
    "id":resqIdsUrls,
    "key":API_KEY
  }

  ur = "https://www.googleapis.com/youtube/v3/videos?" + urllib.parse.urlencode(params)
  with urllib.request.urlopen(ur) as resq:
      items = json.load(resq);
  videos_data =[]
  for it in items["items"]:
    duracion = iso_to_secs(it["contentDetails"]["duration"])

    if duracion > 70 and duracion < 900:

      videos_data.append({
        "id":it["id"],
        "url": 'https://www.youtube.com/watch?v='+it["id"],
        "title":it["snippet"]["title"],
        "duration":it["contentDetails"]["duration"],
        "channel":it['snippet']['channelTitle']
        });
  logger.debug("save data videos",videos_data);
  return videos_data;

def findByName(name:str):
  API_KEY = p.get('API_YOUTUBE').data;

  params = {
    "part": "snippet",
    "type": "video",
    "q": name,
    "maxResults": 10,
    "key": API_KEY,
    "order":"relevance",
    "videoCategoryId":10,
    "videoDuration":"any"
  }
  url = "https://www.googleapis.com/youtube/v3/search?" + urllib.parse.urlencode(params)
  logger.debug("find in api youtube");
  with urllib.request.urlopen(url) as resp:
      data = json.load(resp)
  ids= []
  
  for item in data['items']:
    if('videoId' in item['id']):
      ids.append(item['id']['videoId'])
  logger.debug("enviando lista de ids")
  return getsByID(ids)