"""Comentários do YouTube pela API oficial (grátis, cota de 10.000 unidades/dia por projeto).

Credenciais NUNCA no repositório (ele é público). O script lê, nesta ordem:
  1. a variável de ambiente YT_OAUTH (JSON igual ao arquivo abaixo), ou
  2. ~/.secrets/yt_oauth.json  =  {"client_id": "...", "client_secret": "...",
                                   "tokens": {"sylence": "1//...", "contos": "...", "unseen": "...",
                                              "rankeado": "...", "empire": "..."}}
As chaves ficam no prompt da tarefa "Comentários dos canais"; a tarefa grava o arquivo antes de rodar.

Uso:
  python3 yt_comments.py canais                    # testa os tokens (nome e inscritos de cada canal)
  python3 yt_comments.py pendentes sylence 3       # comentários dos últimos 3 dias SEM resposta do canal (JSON)
  python3 yt_comments.py responder sylence <commentId> "texto"
Custos de cota: listar = 1 unidade por página; responder = 50 unidades (≈200 respostas/dia).
Escopo usado: youtube.force-ssl. Este script só LÊ comentários e RESPONDE; não apaga nem modera nada.
"""
import datetime as dt, json, os, sys, urllib.parse, urllib.request

API = "https://www.googleapis.com/youtube/v3/"
CANAIS = {"sylence": "UC2yQMzFVDLJ7EYf_ryzOOXA", "contos": "UCUJ9CK8qcbApgqPdd6_ad4w",
          "unseen": "UCP_dANDXI_ek8xeZr64cyaA", "rankeado": "UCHcC8D2Qr2h2HAOzuDQJdHg",
          "empire": "UCDooD1RO3JxW3mqsWwpQ4NA"}


def _cred():
    raw = os.environ.get("YT_OAUTH")
    if raw:
        return json.loads(raw)
    return json.load(open(os.path.expanduser("~/.secrets/yt_oauth.json")))


def _token(canal):
    c = _cred()
    d = urllib.parse.urlencode({"client_id": c["client_id"], "client_secret": c["client_secret"],
                                "refresh_token": c["tokens"][canal], "grant_type": "refresh_token"}).encode()
    return json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", d))["access_token"]


def _get(canal, path, params, tok=None):
    tok = tok or _token(canal)
    url = API + path + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + tok})
    return json.load(urllib.request.urlopen(req))


def canais():
    for nome in _cred()["tokens"]:
        try:
            j = _get(nome, "channels", {"part": "snippet,statistics", "mine": "true"})
            it = j["items"][0]
            ok = "OK" if it["id"] == CANAIS.get(nome) else "CANAL ERRADO"
            print(f"{nome}: {it['snippet']['title']} ({it['statistics'].get('subscriberCount')} inscritos) {ok}")
        except Exception as e:
            print(f"{nome}: ERRO {e}")


def pendentes(canal, dias=3):
    """Comentários de nível superior dos últimos `dias` sem nenhuma resposta do próprio canal."""
    tok = _token(canal)
    cid = CANAIS[canal]
    limite = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=float(dias))
    out, page = [], None
    while True:
        p = {"part": "snippet,replies", "allThreadsRelatedToChannelId": cid, "maxResults": 100,
             "order": "time", "textFormat": "plainText"}
        if page:
            p["pageToken"] = page
        j = _get(canal, "commentThreads", p, tok)
        parar = False
        for th in j.get("items", []):
            top = th["snippet"]["topLevelComment"]["snippet"]
            quando = dt.datetime.fromisoformat(top["publishedAt"].replace("Z", "+00:00"))
            if quando < limite:
                parar = True
                break
            if top.get("authorChannelId", {}).get("value") in CANAIS.values():
                continue  # comentário de um dos nossos canais
            respostas = (th.get("replies") or {}).get("comments", [])
            if any(r["snippet"].get("authorChannelId", {}).get("value") == cid for r in respostas):
                continue  # já respondido
            out.append({"commentId": th["id"], "videoId": top.get("videoId"), "autor": top.get("authorDisplayName"),
                        "texto": top.get("textDisplay"), "curtidas": top.get("likeCount", 0),
                        "data": top["publishedAt"]})
        page = j.get("nextPageToken")
        if parar or not page:
            break
    return out


def responder(canal, comment_id, texto):
    tok = _token(canal)
    body = json.dumps({"snippet": {"parentId": comment_id, "textOriginal": texto}}).encode()
    req = urllib.request.Request(API + "comments?part=snippet", data=body, method="POST",
                                 headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json"})
    j = json.load(urllib.request.urlopen(req))
    return j["id"]


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "canais"
    if cmd == "canais":
        canais()
    elif cmd == "pendentes":
        print(json.dumps(pendentes(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 3), ensure_ascii=False, indent=1))
    elif cmd == "responder":
        print("respondido:", responder(sys.argv[2], sys.argv[3], sys.argv[4]))
    else:
        print(__doc__)
