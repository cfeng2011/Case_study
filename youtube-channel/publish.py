"""只向「Gut vs Math」这个新频道发布 en/ 下的英文版。
 publish.py auth-url CLIENT_ID [REDIRECT]   生成授权链接
 publish.py exchange '<跳转后的完整网址>'     换取令牌（存在仓库之外）
 publish.py check                            查看授权的是哪个频道
 publish.py upload ep01                      以私享上传（含封面、字幕）
 publish.py schedule ep02 2027-01-09T12:00:00Z  检查通过后定时公开
 publish.py status ep01 / public ep01        查看处理状态 / 检查通过后公开
client_secret 不经过本脚本：由运行环境的代理附加到 accounts.google.com。"""
import sys,os,json,base64,hashlib,secrets,urllib.parse as U,urllib.request as R,urllib.error
NAME="Gut vs Math"; CID="UCh9LSitt9MMANiQwdHPRsOQ"  # @gutvsmathlab
D=os.path.dirname(os.path.abspath(__file__))+"/en"
C=os.path.expanduser("~/.config/gutvsmath-youtube"); API="https://www.googleapis.com/"
def load(n): return json.load(open(f"{C}/{n}"))
def save(n,o):
    os.makedirs(C,mode=0o700,exist_ok=True)
    with os.fdopen(os.open(f"{C}/{n}",os.O_WRONLY|os.O_CREAT|os.O_TRUNC,0o600),"w") as f: json.dump(o,f)
def http(m,u,data=None,h={},raw=False):
    try: r=R.urlopen(R.Request(u,data,h,method=m),timeout=300)
    except urllib.error.HTTPError as e: sys.exit(f"HTTP {e.code}: {e.read().decode()[:800]}")
    return r if raw else json.loads(r.read() or b"{}")
def token(**k): return http("POST","https://accounts.google.com/o/oauth2/token",U.urlencode(k).encode())
def H(**k): return {"Authorization":"Bearer "+token(grant_type="refresh_token",refresh_token=load("token.json")["refresh_token"])["access_token"],**k}
def channel(h):
    it=http("GET",API+"youtube/v3/channels?part=snippet,statistics&mine=true",None,h).get("items",[])
    if not it: sys.exit("这个账号下没有频道")
    return it[0]
def guard(h,first=False):
    c=channel(h); t=c["snippet"]["title"].strip()
    if c["id"]!=CID: sys.exit(f"拒绝：授权的频道「{t}」({c['id']}) 不是指定的新频道")
    if t!=NAME: sys.exit(f"拒绝：授权的是「{t}」，不是「{NAME}」")
    if first and int(c["statistics"]["videoCount"]) and not os.path.exists(C+"/channel.json"): sys.exit("拒绝：频道里已有视频，不像新频道")
    if os.path.exists(C+"/channel.json") and load("channel.json")["id"]!=c["id"]: sys.exit("拒绝：频道 ID 与首次记录的不同")
    save("channel.json",{"id":c["id"]}); return c
def meta(ep):
    m=json.load(open(f"{D}/{ep}/meta.json")); m["description"]=m["description"].replace("@CHAPTERS@",open(f"{D}/{ep}/chapters.txt").read().strip()); return m
def video(h,ep):
    return http("GET",API+"youtube/v3/videos?part=status,processingDetails,contentDetails&id="+load(ep+".json")["id"],None,h)["items"][0]
def main(a):
    if a[0]=="auth-url":
        v=secrets.token_urlsafe(64); st=secrets.token_urlsafe(16); rd=a[2] if len(a)>2 else "http://localhost"
        save("pending.json",{"v":v,"state":st,"redirect":rd,"client_id":a[1]})
        print("https://accounts.google.com/o/oauth2/v2/auth?"+U.urlencode(dict(client_id=a[1],redirect_uri=rd,response_type="code",scope="https://www.googleapis.com/auth/youtube.force-ssl https://www.googleapis.com/auth/yt-analytics.readonly",access_type="offline",prompt="consent select_account",state=st,code_challenge_method="S256",code_challenge=base64.urlsafe_b64encode(hashlib.sha256(v.encode()).digest()).rstrip(b"=").decode())))
    elif a[0]=="exchange":
        q=U.parse_qs(U.urlparse(a[1]).query); p=load("pending.json")
        if q.get("state")!=[p["state"]]: sys.exit("state 不匹配，请重新生成链接")
        t=token(grant_type="authorization_code",code=q["code"][0],redirect_uri=p["redirect"],code_verifier=p["v"]); save("token.json",{"refresh_token":t["refresh_token"]}); os.remove(C+"/pending.json"); print("授权成功")
    elif a[0]=="check": c=channel(H()); print(c["id"],c["snippet"]["title"],c["statistics"])
    elif a[0]=="upload":
        ep=a[1]; h=H(); guard(h,True)
        if os.path.exists(f"{C}/{ep}.json"): sys.exit("已上传过："+load(ep+".json")["id"])
        m=meta(ep); f=open(f"{D}/{ep}/{ep}.mp4","rb").read()
        b={"snippet":{"title":m["title"],"description":m["description"],"tags":m["tags"],"categoryId":"27","defaultLanguage":"en","defaultAudioLanguage":"en"},"status":{"privacyStatus":"private","selfDeclaredMadeForKids":False}}
        r=http("POST",API+"upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",json.dumps(b).encode(),{**h,"Content-Type":"application/json; charset=UTF-8","X-Upload-Content-Type":"video/mp4"},True)
        i=http("PUT",r.headers["Location"],f,{**h,"Content-Type":"video/mp4"})["id"]; save(ep+".json",{"id":i}); print("已私享上传 https://youtu.be/"+i,flush=True)
        x="fzj"+secrets.token_hex(8); s=json.dumps({"snippet":{"videoId":i,"language":"en","name":"English"}})
        body=f"--{x}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{s}\r\n--{x}\r\nContent-Type: application/octet-stream\r\n\r\n".encode()+open(f"{D}/{ep}/{ep}.en.srt","rb").read()+f"\r\n--{x}--".encode()
        http("POST",API+"upload/youtube/v3/captions?uploadType=multipart&part=snippet",body,{**h,"Content-Type":"multipart/related; boundary="+x}); print("字幕完成",flush=True)
        http("POST",API+f"upload/youtube/v3/thumbnails/set?videoId={i}",open(f"{D}/{ep}/thumbnail.png","rb").read(),{**h,"Content-Type":"image/png"}); print("封面完成")
    elif a[0]=="status": h=H(); guard(h); print(json.dumps(video(h,a[1]),ensure_ascii=False,indent=1))
    elif a[0] in("public","schedule"):
        h=H(); guard(h); v=video(h,a[1])
        if v["status"]["uploadStatus"]!="processed": sys.exit("还没处理完："+v["status"]["uploadStatus"])
        s={k:v["status"][k] for k in("license","embeddable","publicStatsViewable","selfDeclaredMadeForKids") if k in v["status"]}; s["privacyStatus"]="public"
        if a[0]=="schedule": s.update(privacyStatus="private",publishAt=a[2])
        r=http("PUT",API+"youtube/v3/videos?part=status",json.dumps({"id":v["id"],"status":s}).encode(),{**h,"Content-Type":"application/json"}); print(r["status"]["privacyStatus"],r["status"].get("publishAt",""),"https://youtu.be/"+v["id"])
    else: sys.exit(__doc__)
if __name__=="__main__": main(sys.argv[1:]) if len(sys.argv)>1 else print(__doc__)
