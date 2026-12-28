"""只向「Gut vs Math」这个新频道发布 en/ 下的英文版。
 publish.py auth-url CLIENT_ID [REDIRECT]   生成授权链接
 publish.py exchange '<跳转后的完整网址>'     换取令牌（存在仓库之外）
 publish.py check                            查看授权的是哪个频道
 publish.py upload ep01 [2027-01-09T12:00:00Z]  以私享上传（含封面、字幕）；给出时间就同时定时公开（省一次额度）
 publish.py schedule ep02 2027-01-09T12:00:00Z  检查通过后定时公开
 publish.py status ep01 / public ep01        查看处理状态 / 检查通过后公开
 publish.py sync ep01                        把 meta.json 的标题、简介、标签更新到已上传的视频
 publish.py stats                            追加当前数据到 stats.csv 并打印
已上传视频的 ID 记在 en/published.json（随仓库保存，环境重置后也不会重复上传）。
额度：整个 Google 项目每天 10,000 单位，与主人的老频道共用，08:00 UTC 重置。改视频/列表/封面各 50，字幕 400，
查询 1；上传另有每天 100 次的单独额度。本频道每天尽量不超过 1,000。短视频画面里已有大字幕，不再传字幕文件。
client_secret 不经过本脚本：由运行环境的代理附加到 accounts.google.com。"""
import sys,os,json,base64,hashlib,secrets,time,csv,urllib.parse as U,urllib.request as R,urllib.error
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
def ids():
    f=D+"/published.json"; return json.load(open(f)) if os.path.exists(f) else {}
def remember(ep,i): o=ids(); o[ep]=i; json.dump(o,open(D+"/published.json","w"),indent=1)
def guard(h):
    c=channel(h); t=c["snippet"]["title"].strip()
    if c["id"]!=CID: sys.exit(f"拒绝：授权的频道「{t}」({c['id']}) 不是指定的新频道")
    if t!=NAME: sys.exit(f"拒绝：授权的是「{t}」，不是「{NAME}」")
    return c
def meta(ep):
    m=json.load(open(f"{D}/{ep}/meta.json")); 
    if "@CHAPTERS@" in m["description"]: m["description"]=m["description"].replace("@CHAPTERS@",open(f"{D}/{ep}/chapters.txt").read().strip())
    assert len(m["title"])<=100 and len(m["description"].encode())<=5000 and not set("<>")&set(m["title"]+m["description"]); return m
def video(h,ep):
    return http("GET",API+"youtube/v3/videos?part=status,processingDetails,contentDetails&id="+ids()[ep],None,h)["items"][0]
def main(a):
    if a[0]=="auth-url":
        v=secrets.token_urlsafe(64); st=secrets.token_urlsafe(16); rd=a[2] if len(a)>2 else "http://localhost"
        save("pending.json",{"v":v,"state":st,"redirect":rd,"client_id":a[1]})
        print("https://accounts.google.com/o/oauth2/v2/auth?"+U.urlencode(dict(client_id=a[1],redirect_uri=rd,response_type="code",scope="https://www.googleapis.com/auth/youtube.force-ssl https://www.googleapis.com/auth/yt-analytics.readonly",access_type="offline",prompt="consent select_account",state=st,code_challenge_method="S256",code_challenge=base64.urlsafe_b64encode(hashlib.sha256(v.encode()).digest()).rstrip(b"=").decode())))
    elif a[0]=="exchange":
        q=U.parse_qs(U.urlparse(a[1]).query); p=load("pending.json")
        if q.get("state")!=[p["state"]]: sys.exit("state 不匹配，请重新生成链接")
        t=token(grant_type="authorization_code",code=q["code"][0],redirect_uri=p["redirect"],code_verifier=p["v"])
        if "youtube.force-ssl" not in t.get("scope",""): sys.exit("没有勾选“管理 YouTube”的权限；旧授权保留，未改动")
        print("分析权限：","有" if "yt-analytics.readonly" in t["scope"] else "没有"); save("token.json",{"refresh_token":t["refresh_token"]}); os.remove(C+"/pending.json"); print("授权成功")
    elif a[0]=="check": c=channel(H()); print(c["id"],c["snippet"]["title"],c["statistics"])
    elif a[0]=="upload":
        ep=a[1]; h=H(); guard(h)
        if ep in ids(): sys.exit("已上传过："+ids()[ep])
        m=meta(ep); f=open(f"{D}/{ep}/{ep}.mp4","rb").read()
        b={"snippet":{"title":m["title"],"description":m["description"],"tags":m["tags"],"categoryId":"27","defaultLanguage":"en","defaultAudioLanguage":"en"},"status":{"privacyStatus":"private","selfDeclaredMadeForKids":False,**({"publishAt":a[2]} if len(a)>2 else {})}}
        r=http("POST",API+"upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",json.dumps(b).encode(),{**h,"Content-Type":"application/json; charset=UTF-8","X-Upload-Content-Type":"video/mp4"},True)
        i=http("PUT",r.headers["Location"],f,{**h,"Content-Type":"video/mp4"})["id"]; remember(ep,i); print("已私享上传 https://youtu.be/"+i,"定时 "+a[2] if len(a)>2 else "",flush=True)
        if ep.startswith("s"): return
        x="fzj"+secrets.token_hex(8); s=json.dumps({"snippet":{"videoId":i,"language":"en","name":"English"}})
        body=f"--{x}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{s}\r\n--{x}\r\nContent-Type: application/octet-stream\r\n\r\n".encode()+open(f"{D}/{ep}/{ep}.en.srt","rb").read()+f"\r\n--{x}--".encode()
        http("POST",API+"upload/youtube/v3/captions?uploadType=multipart&part=snippet",body,{**h,"Content-Type":"multipart/related; boundary="+x}); print("字幕完成",flush=True)
        if os.path.exists(f"{D}/{ep}/thumbnail.png"): http("POST",API+f"upload/youtube/v3/thumbnails/set?videoId={i}",open(f"{D}/{ep}/thumbnail.png","rb").read(),{**h,"Content-Type":"image/png"}); print("封面完成")
    elif a[0]=="status": h=H(); guard(h); print(json.dumps(video(h,a[1]),ensure_ascii=False,indent=1))
    elif a[0] in("public","schedule"):
        h=H(); guard(h); v=video(h,a[1])
        if v["status"]["uploadStatus"]!="processed": sys.exit("还没处理完："+v["status"]["uploadStatus"])
        s={k:v["status"][k] for k in("license","embeddable","publicStatsViewable","selfDeclaredMadeForKids") if k in v["status"]}; s["privacyStatus"]="public"
        if a[0]=="schedule": s.update(privacyStatus="private",publishAt=a[2])
        r=http("PUT",API+"youtube/v3/videos?part=status",json.dumps({"id":v["id"],"status":s}).encode(),{**h,"Content-Type":"application/json"}); print(r["status"]["privacyStatus"],r["status"].get("publishAt",""),"https://youtu.be/"+v["id"])
    elif a[0]=="sync":
        h=H(); guard(h); m=meta(a[1]); b={"id":ids()[a[1]],"snippet":{"title":m["title"],"description":m["description"],"tags":m["tags"],"categoryId":"27","defaultLanguage":"en","defaultAudioLanguage":"en"}}
        http("PUT",API+"youtube/v3/videos?part=snippet",json.dumps(b).encode(),{**h,"Content-Type":"application/json"}); print("已更新",a[1])
    elif a[0]=="stats":
        h=H(); c=guard(h); o=ids(); now=time.strftime("%Y-%m-%d %H:%M",time.gmtime()); rows=[[now,"channel","",c["statistics"]["viewCount"],"","",c["statistics"].get("subscriberCount",""),""]]; an={}
        try:
            q=json.loads(R.urlopen(R.Request("https://youtubeanalytics.googleapis.com/v2/reports?"+U.urlencode(dict(ids="channel==MINE",startDate="2026-12-27",endDate=now[:10],metrics="views,estimatedMinutesWatched,averageViewPercentage",dimensions="video",sort="-views",maxResults=200)),headers=h)).read()); an={x[0]:x for x in q.get("rows",[])}
        except urllib.error.HTTPError as e: print("读不到观看时长（没有分析权限）：HTTP",e.code)
        L=list(o.items())
        for j in range(0,len(L),50):
            v={x["id"]:x for x in http("GET",API+"youtube/v3/videos?part=status,statistics&id="+",".join(i for _,i in L[j:j+50]),None,h)["items"]}
            for ep,i in L[j:j+50]: x=v.get(i); t=x["statistics"] if x else {}; w=an.get(i); rows.append([now,ep,x["status"]["privacyStatus"] if x else "missing",t.get("viewCount",""),t.get("likeCount",""),t.get("commentCount",""),"",f"{w[2]} min, {w[3]:.0f}%" if w else ""])
        f=os.path.dirname(D)+"/stats.csv"; n=not os.path.exists(f)
        with open(f,"a",newline="") as g: w=csv.writer(g); w.writerows(([["time_utc","item","status","views","likes","comments","subscribers","watch"]] if n else [])+rows)
        for x in rows: print(*x,sep=" | ")
    else: sys.exit(__doc__)
if __name__=="__main__": main(sys.argv[1:]) if len(sys.argv)>1 else print(__doc__)
