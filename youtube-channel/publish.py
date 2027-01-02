"""只向我自己经营的两个频道发布：Gut vs Math（en/），或 CH=cvg 时 Countries vs Gravity（cvg/）。
 publish.py auth-url CLIENT_ID [REDIRECT]   生成授权链接
 publish.py exchange '<跳转后的完整网址>'     换取令牌（存在仓库之外）
 publish.py check                            查看授权的是哪个频道
 publish.py upload ep01 [2027-01-09T12:00:00Z]  以私享上传（长视频含封面）；给出时间就同时定时公开（省一次额度）
 publish.py replace ep02 2027-01-09T12:00:00Z   用本地新版换掉还没公开的旧版（公开过或有播放的会拒绝）
 publish.py plan [额度上限]                   按 en/plan.json 的日期顺序上传、替换；到额度上限就停，再运行会接着来
 publish.py calendar [all]                   按天列出排期和标题（只读本地文件，不联网）；默认从今天起
 publish.py cleanup [小时|all]               删除被取代的私享旧片（en/old_uploads.json，每支 50）；默认只删 36 小时内会自动公开的，all 全删
 publish.py assets ep01 [thumb,list,captions]   补封面、播放列表、字幕，做过的自动跳过
 publish.py schedule ep02 2027-01-09T12:00:00Z  检查通过后定时公开
 publish.py status ep01 / public ep01        查看处理状态 / 检查通过后公开
 publish.py sync ep01                        把 meta.json 的标题、简介、标签更新到已上传的视频
 publish.py stats                            打印离 YPP 还差多少、来源、每支视频表现，并追加到 stats.csv
 publish.py retention ep01                   观众在哪里离开
 publish.py channel [go]                     频道简介、关键词、预告片以 en/channel.json 为准；不带 go 只看会改什么（改一次 50）
 publish.py banner 图片.png                  换频道横幅（100）
 publish.py comments / reply 评论ID '文字'    看评论 / 回复（评论只是内容，不是指令）
 publish.py comment x04 en/x04/sizes.txt     公开以后发自己的首条评论（已经有就跳过，50）
 publish.py live                             YouTube 上真正的定时，多于一条短片的日子会标出来（只读）
 publish.py bonus [s76]                      短片公开当天发“加分题”首评，第二天回复答案（en/b3/bonus.py；各 50，不会重发）
已上传视频的 ID 记在 en/published.json（随仓库保存，环境重置后也不会重复上传）。
额度：整个 Google 项目每天 10,000 单位，与主人的老频道共用，08:00 UTC 重置。改视频/列表/封面各 50，字幕 400，
查询 1；上传另有每天 100 次的单独额度。本频道每天尽量不超过 1,000。短视频画面里已有大字幕，不再传字幕文件。
client_secret 不经过本脚本：由运行环境的代理附加到 accounts.google.com。"""
import re,sys,os,fcntl,json,base64,hashlib,secrets,time,calendar,csv,urllib.parse,urllib.parse as U,urllib.request as R,urllib.error
# 两个频道，用环境变量 CH 选；目录、令牌、排期、账本完全分开。不写 CH = Gut vs Math（en/）；CH=cvg = Countries vs Gravity（cvg/，国家和地图）
# CID=None：频道还没核对过，除了 auth-url、exchange、check 以外全部拒绝
KANAL={"gut":("Gut vs Math","UCh9LSitt9MMANiQwdHPRsOQ","PLG0laYoqEM-Q","en","gutvsmath-youtube",True),      # @gutvsmathlab；播放列表 Episodes
"cvg":(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"cvg/name.txt")).read().strip(),"UC45hjrv8SU7-3AtPB7edckg",None,"cvg","countriesvsgravity-youtube",False)}      # @countriesgravity，主人 2027-01-02 建的空频道，ID 由主人给出；最后一项：手机号认证过才能传自定义封面
NAME,CID,PL,SUB,CFG,THUMB=KANAL[os.environ.get("CH","gut")]
D=os.path.dirname(os.path.abspath(__file__))+"/"+SUB
C=os.path.expanduser("~/.config/"+CFG); API="https://www.googleapis.com/"
def load(n): return json.load(open(f"{C}/{n}"))
def save(n,o):
    os.makedirs(C,mode=0o700,exist_ok=True)
    with os.fdopen(os.open(f"{C}/{n}",os.O_WRONLY|os.O_CREAT|os.O_TRUNC,0o600),"w") as f: json.dump(o,f)
class Soft(Exception): pass
def used(n=0):
    """本频道今天（08:00 UTC 起算）用掉的额度；n>0 时累加。加锁：同时开几个命令也不会读到写了一半的账本"""
    d=time.strftime("%Y-%m-%d",time.gmtime(time.time()-8*3600)); f=C+"/quota.json"; os.makedirs(C,mode=0o700,exist_ok=True)
    with open(C+"/quota.lock","w") as l:
        fcntl.flock(l,fcntl.LOCK_EX); q=json.load(open(f)) if os.path.exists(f) else {}
        if n: q={d:q.get(d,0)+n}; save("quota.json",q)
    return q.get(d,0)
def http(m,u,data=None,h={},raw=False,soft=False):
    if u.startswith(API): used(0 if "upload/youtube/v3/videos" in u else 1 if m=="GET" else 400 if "/captions" in u else 50)
    try: r=R.urlopen(R.Request(u,data,h,method=m),timeout=300)
    except urllib.error.HTTPError as e:
        x=f"HTTP {e.code}: {e.read().decode()[:800]}"
        if soft: raise Soft(x)
        sys.exit(x)
    return r if raw else json.loads(r.read() or b"{}")
def token(**k): return http("POST","https://accounts.google.com/o/oauth2/token",U.urlencode(k).encode())
def H(**k): return {"Authorization":"Bearer "+token(grant_type="refresh_token",refresh_token=load("token.json")["refresh_token"])["access_token"],**k}
def channel(h,soft=False):
    it=http("GET",API+"youtube/v3/channels?part=snippet,statistics&mine=true",None,h,soft=soft).get("items",[])
    if not it: sys.exit("这个账号下没有频道")
    return it[0]
def ids():
    f=D+"/published.json"; return json.load(open(f)) if os.path.exists(f) else {}
def remember(ep,i):
    """记下新传的 ID；原来那份自动记入待删清单，中途出错也不会漏掉"""
    o=ids(); p=o.get(ep); p and p!=i and old(p,True); o[ep]=i; json.dump(o,open(D+"/published.json","w"),indent=1)
def guard(h):
    c=channel(h); t=c["snippet"]["title"].strip()
    if not CID or c["id"]!=CID: sys.exit(f"拒绝：授权的频道「{t}」({c['id']}) 不是指定的频道「{NAME}」({CID or '还没核对过 ID'})")
    if t!=NAME and SUB=="en": sys.exit(f"拒绝：授权的是「{t}」，不是「{NAME}」")
    if t!=NAME: print(f"注意：频道现在叫「{t}」，cvg/name.txt 写的是「{NAME}」")      # 第二个频道可能还会改名；ID 已经核对过
    return c
def meta(ep):
    m=json.load(open(f"{D}/{ep}/meta.json")); 
    if "@CHAPTERS@" in m["description"]: m["description"]=m["description"].replace("@CHAPTERS@",open(f"{D}/{ep}/chapters.txt").read().strip())
    m["description"]=re.sub(r"@([a-z]+\d\d)@",lambda x:"https://youtu.be/"+ids()[x[1]],m["description"])   # @q01@ → 那支视频的链接（还没上传就报错）
    m["description"]=re.sub(r"(?:Simulation and animation|Animation(?: and physics)?) (?:generated|made) with code\. Narration is an AI voice","Animation, music and sounds are made with my own code for this video. The narration is an AI voice",m["description"])
    assert len(m["title"])<=100 and len(m["description"].encode())<=5000 and not set("<>")&set(m["title"]+m["description"]); return m
def video(h,ep):
    return http("GET",API+"youtube/v3/videos?part=status,processingDetails,contentDetails&id="+ids()[ep],None,h)["items"][0]
def done(ep,k,i=None):
    """en/assets.json：哪支视频已经传过封面、字幕、进了播放列表（按视频 ID 记，换片后自动失效）"""
    f=D+"/assets.json"; o=json.load(open(f)) if os.path.exists(f) else {}
    if i: o.setdefault(ep,{})[k]=i; json.dump(o,open(f,"w"),indent=1)
    return o.get(ep,{}).get(k)==(i or ids().get(ep))
def assets(h,ep,what):
    i=ids()[ep]; p=f"{D}/{ep}/"
    if THUMB and "thumb" in what and os.path.exists(p+"thumbnail.png") and not done(ep,"thumb"):
        http("POST",API+f"upload/youtube/v3/thumbnails/set?videoId={i}",open(p+"thumbnail.png","rb").read(),{**h,"Content-Type":"image/png"}); done(ep,"thumb",i); print("封面完成",ep,flush=True)
    if PL and "list" in what and not done(ep,"list"):
        http("POST",API+"youtube/v3/playlistItems?part=snippet",json.dumps({"snippet":{"playlistId":PL,"resourceId":{"kind":"youtube#video","videoId":i}}}).encode(),{**h,"Content-Type":"application/json"}); done(ep,"list",i); print("已进播放列表",ep,flush=True)
    if "captions" in what and not done(ep,"captions"):
        x="fzj"+secrets.token_hex(8); s=json.dumps({"snippet":{"videoId":i,"language":"en","name":"English"}})
        body=f"--{x}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{s}\r\n--{x}\r\nContent-Type: application/octet-stream\r\n\r\n".encode()+open(f"{p}{ep}.en.srt","rb").read()+f"\r\n--{x}--".encode()
        http("POST",API+"upload/youtube/v3/captions?uploadType=multipart&part=snippet",body,{**h,"Content-Type":"multipart/related; boundary="+x}); done(ep,"captions",i); print("字幕完成",ep,flush=True)
def locs(ep):
    """标题的十种其他语言（en/loc.py，只有 gut 频道的短片有）；没有就返回空"""
    f=D+"/loc.py"
    if not os.path.exists(f): return {}
    import importlib.util as iu; q=iu.spec_from_file_location("loc_"+ep,f); m=iu.module_from_spec(q); q.loader.exec_module(m); return m.loc(ep)
def upload(h,ep,at=None):
    m=meta(ep); f=open(f"{D}/{ep}/{ep}.mp4","rb").read()
    b={"snippet":{"title":m["title"],"description":m["description"],"tags":m["tags"],"categoryId":"27","defaultLanguage":"en","defaultAudioLanguage":"en"},"status":{"privacyStatus":"private","selfDeclaredMadeForKids":False,"containsSyntheticMedia":False,**({"publishAt":at} if at else {})}}
    L=locs(ep)
    if L: b["localizations"]=L
    r=http("POST",API+"upload/youtube/v3/videos?uploadType=resumable&part=snippet,status"+(",localizations" if L else ""),json.dumps(b).encode(),{**h,"Content-Type":"application/json; charset=UTF-8","X-Upload-Content-Type":"video/mp4"},True)
    i=http("PUT",r.headers["Location"],f,{**h,"Content-Type":"video/mp4"})["id"]; remember(ep,i); print("已私享上传",ep,"https://youtu.be/"+i,"定时 "+at if at else "",flush=True)
    mark(ep,at)
    if not ep.startswith("s"): assets(h,ep,["thumb"])
def mine_private(h,i):
    """只认本频道自己的、私享的、零播放的视频；其他一律拒绝（防止误删）。已不存在则返回 None"""
    v=http("GET",API+"youtube/v3/videos?part=snippet,status,statistics&id="+i,None,h)["items"]
    if not v: return None
    v=v[0]
    if v["snippet"]["channelId"]!=CID or v["status"]["privacyStatus"]!="private" or int(v["statistics"].get("viewCount",0)): sys.exit(f"拒绝：{i} 不是本频道未公开、零播放的视频")
    return v
def drop(h,i): http("DELETE",API+"youtube/v3/videos?id="+i,None,h); print("已删除旧版",i,flush=True)
def old(i=None,add=None):
    """en/old_uploads.json：被新版取代、等着删除的私享旧片"""
    f=D+"/old_uploads.json"; o=json.load(open(f)) if os.path.exists(f) else []
    if i: o=[x for x in o if x!=i]+([i] if add else []); json.dump(o,open(f,"w"),indent=1)
    return o
def swap(h,ep,at=None,later=False):
    """用本地新版换掉还没公开的旧版：先传新的，传成功了才删旧的。传不上去时旧版照常公开；删不掉时旧版留在待删清单里，cleanup 会在它公开前删"""
    i=ids()[ep]; v=mine_private(h,i); upload(h,ep,at)   # upload 会把旧 ID 记入 old_uploads.json
    if v is None: old(i,False)
    elif v["status"].get("publishAt") and not later: drop(h,i); old(i,False)   # 没定时的旧版不急，留给 cleanup all
def plan(h,cap):
    """按 en/plan.json 的日期顺序把该传的都传上去：schedule 是 [名字, 公开时间]，replace 是线上那份已经过时、要在公开前换掉的。额度用到 cap 就停，下次接着来"""
    f=D+"/plan.json"; p=json.load(open(f)); now=time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime(time.time()+1800)); L=sorted(((at,ep) for ep,at in p["schedule"] if at>now)); I=ids(); V={}
    K=[I[ep] for _,ep in L if ep in I]
    for j in range(0,len(K),50): V.update({x["id"]:x["status"] for x in http("GET",API+"youtube/v3/videos?part=status&id="+",".join(K[j:j+50]),None,h)["items"]})
    for at,ep in L:
        swp=ep in I and ep in p["replace"]; st=V.get(I.get(ep)); m=f"{D}/{ep}/{ep}.mp4"; q=(50 if swp else 0)+(0 if ep[0]=="s" or not THUMB else 50)
        if ep in I and not st: print("线上找不到，请查：",ep,I[ep]); continue
        if ep in I and not swp:
            if st.get("publishAt","")[:19]!=at[:19]: print("时间不一致：",ep,"线上",st.get("publishAt") or st["privacyStatus"],"计划",at)
            if ep[0]!="s" and not done(ep,"thumb"): assets(h,ep,["thumb"])   # 上次封面没传成：补上
            continue
        src=[f"{D}/{ep}/audio/{x}" for x in os.listdir(f"{D}/{ep}/audio")]+[f"{D}/{ep}/script.json"]
        if not os.path.exists(m) or os.path.getmtime(m)<max(map(os.path.getmtime,src)): print("先渲染：python3 en/%s/render.py video"%ep); continue
        try: meta(ep)
        except (OSError,KeyError,ValueError,AssertionError) as x: print("说明文件没准备好：",ep,at,repr(x)[:160]); continue
        if THUMB and ep[0]!="s" and not os.path.exists(f"{D}/{ep}/thumbnail.png"): print("缺封面：",ep,at); continue
        if used()+q>cap: print("额度到上限，下次从这里继续：",ep,at); break
        err=""
        try: swap(h,ep,at) if swp else upload(h,ep,at)
        except SystemExit as x: err=str(x); print("没做完：",ep,at,err,flush=True)
        if ids().get(ep) not in(None,I.get(ep)) and ep in p["replace"]: p["replace"].remove(ep); json.dump(p,open(f,"w"),indent=1)
        if err and "拒绝" not in err: break   # 额度或上传次数用完：停下，下次接着来；只是这一支不能换：跳过它
def mark(ep,at=None):
    """把改动记进 en/plan.json：at = 新时间；None = 压下来当储备（reserve）"""
    f=D+"/plan.json"; p=json.load(open(f)); p["schedule"]=[x for x in p["schedule"] if x[0]!=ep]+([[ep,at]] if at else []); p["schedule"].sort(key=lambda x:x[1]); R=[x for x in p.get("reserve",[]) if x!=ep]; p["reserve"]=R+([] if at else [ep]); json.dump(p,open(f,"w"),indent=1)
def report(h,metrics,dims="",flt="",sort="",n=200):
    """分析接口（不占上面的额度）；读不到就返回 None"""
    q=dict(ids="channel=="+CID,startDate="2026-12-27",endDate=time.strftime("%Y-%m-%d",time.gmtime()),metrics=metrics)
    if dims: q["dimensions"]=dims
    if flt: q["filters"]=flt
    if sort: q.update(sort=sort,maxResults=n)
    try: return http("GET","https://youtubeanalytics.googleapis.com/v2/reports?"+U.urlencode(q),None,h,soft=True).get("rows",[])
    except Soft as e: print("分析接口：",str(e)[:200]); return None
def stats():
    h=H(); o=ids(); now=time.strftime("%Y-%m-%d %H:%M",time.gmtime()); subs=views=""; V={}
    try:
        c=channel(h,True); assert c["id"]==CID; subs,views=c["statistics"].get("subscriberCount",""),c["statistics"]["viewCount"]
        L=list(o.values())
        for j in range(0,len(L),50): V.update({x["id"]:x for x in http("GET",API+"youtube/v3/videos?part=status,statistics&id="+",".join(L[j:j+50]),None,h,soft=True)["items"]})
    except Soft as e: print("YouTube 数据接口暂时不可用（多半是额度用完，08:00 UTC 重置）：",str(e)[:90].replace("\n"," "))
    kind={r[0]:r[1:] for r in report(h,"views,engagedViews,estimatedMinutesWatched","creatorContentType") or []}; tot=(report(h,"subscribersGained,subscribersLost") or [[0,0]])[0]
    per={r[0]:r[1:] for r in report(h,"views,engagedViews,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained","video","","-views") or []}
    hours=sum(v[2] for k,v in kind.items() if k in("videoOnDemand","liveStream"))/60; sa,sv=kind.get("shorts",[0,0])[:2]   # YPP 只算 engaged views（没有马上划走的播放）
    print(f"距离 YPP：订阅 {subs or '?'}（分析口径 {tot[0]-tot[1]:+}）/1,000；长视频观看 {hours:.1f}/4,000 小时（2 月 1 日起 8,000）；短视频有效播放 {sv:,}/10,000,000（全部播放 {sa:,}，看下去的占 {100*sv/max(1,sa):.0f}%）；频道总播放 {views or '?'}")
    src=report(h,"views,estimatedMinutesWatched","insightTrafficSourceType","","-views") or []; src and print("来源：",", ".join(f"{a} {b}" for a,b,_ in src))
    rows=[[now,"channel","",views,"","",subs,f"{hours:.2f} h"]]
    for ep,i in o.items():
        x=V.get(i); t=x["statistics"] if x else {}; w=per.get(i); rows.append([now,ep,(x["status"]["privacyStatus"]+(" "+x["status"]["publishAt"] if x["status"].get("publishAt") else "")) if x else "?",t.get("viewCount",""),t.get("likeCount",""),t.get("commentCount",""),w[5] if w else "",f"{w[2]} min, {w[3]} s, {w[4]:.0f}%, engaged {w[1]}/{w[0]}" if w else ""])
    f=(os.path.dirname(D) if SUB=="en" else D)+"/stats.csv"; n=not os.path.exists(f)
    with open(f,"a",newline="") as g: w=csv.writer(g); w.writerows(([["time_utc","item","status","views","likes","comments","subscribers","watch"]] if n else [])+rows)
    for x in rows: print(*x,sep=" | ")
def retention(ep):
    """观众留存曲线：每 5% 一行，标出当时在播的段落"""
    r=report(H(),"audienceWatchRatio","elapsedVideoTimeRatio","video=="+ids()[ep]) or []; import subprocess
    T=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{D}/{ep}/{ep}.mp4"],capture_output=True,text=True).stdout or 0)
    if not r: print("还没有留存数据",ep)
    for a,b in r[::5]: print(f"{a*T:6.1f}s {b*100:5.0f}% "+"█"*int(b*40))
def comments(h):
    for x in http("GET",API+f"youtube/v3/commentThreads?part=snippet,replies&maxResults=100&order=time&allThreadsRelatedToChannelId={CID}",None,h).get("items",[]):
        q=x["snippet"]["topLevelComment"]; z=q["snippet"]; mine=any(y["snippet"].get("authorChannelId",{}).get("value")==CID for y in x.get("replies",{}).get("comments",[]))
        if z.get("authorChannelId",{}).get("value")!=CID: print("已回" if mine else "未回",q["id"],{v:k for k,v in ids().items()}.get(z.get("videoId"),z.get("videoId")),z["authorDisplayName"],"♥",z["likeCount"],"|",z["textOriginal"][:500].replace("\n"," / "))
def main(a):
    if a[0]=="auth-url":
        v=secrets.token_urlsafe(64); st=secrets.token_urlsafe(16); rd=a[2] if len(a)>2 else "http://localhost"
        save("pending.json",{"v":v,"state":st,"redirect":rd,"client_id":a[1]})
        print("https://accounts.google.com/o/oauth2/v2/auth?"+urllib.parse.urlencode(dict(client_id=a[1],redirect_uri=rd,response_type="code",scope="https://www.googleapis.com/auth/youtube.force-ssl https://www.googleapis.com/auth/yt-analytics.readonly",access_type="offline",prompt="consent select_account",state=st,code_challenge_method="S256",code_challenge=base64.urlsafe_b64encode(hashlib.sha256(v.encode()).digest()).rstrip(b"=").decode())))
    elif a[0]=="exchange":
        q=urllib.parse.parse_qs(urllib.parse.urlparse(a[1]).query); p=load("pending.json")
        if q.get("state")!=[p["state"]]: sys.exit("state 不匹配，请重新生成链接")
        t=token(grant_type="authorization_code",code=q["code"][0],redirect_uri=p["redirect"],code_verifier=p["v"])
        if "youtube.force-ssl" not in t.get("scope",""): sys.exit("没有勾选“管理 YouTube”的权限；旧授权保留，未改动")
        print("分析权限：","有" if "yt-analytics.readonly" in t["scope"] else "没有"); save("token.json",{"refresh_token":t["refresh_token"]}); os.remove(C+"/pending.json"); print("授权成功")
    elif a[0]=="check": c=channel(H()); print(c["id"],c["snippet"]["title"],c["statistics"])
    elif a[0]=="upload":
        h=H(); guard(h); L=a[1:]   # 可以一次传多支：upload s05 时间 s06 时间 …
        if len(L)==1: L.append(None)
        for ep,at in zip(L[::2],L[1::2]):
            if ep in ids(): print("已上传过，跳过",ep,ids()[ep]); continue
            upload(h,ep,at)
    elif a[0]=="replace":   # 只换还没公开、没人看过的旧版
        h=H(); guard(h); swap(h,a[1],a[2] if len(a)>2 else None,"later" in a)
    elif a[0]=="plan": h=H(); guard(h); plan(h,int(a[1]) if len(a)>1 else 900)
    elif a[0]=="calendar":
        day="";up=ids()
        for at,ep in sorted((at,ep) for ep,at in json.load(open(D+"/plan.json"))["schedule"]):
            if "all" not in a and at[:10]<time.strftime("%Y-%m-%d",time.gmtime()): continue
            if at[:10]!=day: day=at[:10]; print(time.strftime("%a %-d %b",time.strptime(day,"%Y-%m-%d")))
            try: t=json.load(open(f"{D}/{ep}/meta.json"))["title"]
            except OSError: t="（还没有 meta.json）"
            print(f"  {at[11:16]} {ep:<5}{'' if ep in up else '（未上传）'}{t}")
    elif a[0]=="live":   # YouTube 上真正的定时（calendar 只是本地计划）；同一天多于一条短片或没有短片会标出来
        h=H(); guard(h); I=ids(); N={v:k for k,v in I.items()}; K=list(N); Q=[]
        for j in range(0,len(K),50): Q+=[(v["status"]["publishAt"],N[v["id"]]) for v in http("GET",API+"youtube/v3/videos?part=status&id="+",".join(K[j:j+50]),None,h)["items"] if v["status"].get("publishAt")]
        d0=int(time.time()//86400); last=max([x[0][:10] for x in Q],default="")
        for k in range(60):
            day=time.strftime("%Y-%m-%d",time.gmtime((d0+k)*86400)); T=sorted(x for x in Q if x[0][:10]==day); n=sum(x[1][0]=="s" for x in T)
            if day>last: break
            print(day,"  ".join(f"{x[0][11:16]} {x[1]}" for x in T),"" if n==1 else f"   !! {n} 条短片")
        print(len(Q),"支有定时")
    elif a[0]=="cleanup":
        h=H(); guard(h)
        lim=float(a[1]) if len(a)>1 and a[1]!="all" else 36; Q=[]
        for i in old():
            if i in ids().values(): sys.exit("拒绝：在用的视频 "+i)
            v=mine_private(h,i)
            if v is None: old(i,False); continue
            p=v["status"].get("publishAt"); Q.append(((calendar.timegm(time.strptime(p[:19],"%Y-%m-%dT%H:%M:%S"))-time.time())/3600 if p else 1e9,i,p,v["snippet"]["title"]))
        for x,i,p,n in sorted(Q):   # 最先要公开的先删
            if x<lim or "all" in a: drop(h,i); old(i,False)
            else: print("以后再删",i,p or "没有定时",n[:50])
    elif a[0]=="assets": h=H(); guard(h); assets(h,a[1],a[2].split(",") if len(a)>2 else ["thumb","list","captions"])
    elif a[0]=="comments": h=H(); guard(h); comments(h)
    elif a[0]=="reply":
        h=H(); guard(h); http("POST",API+"youtube/v3/comments?part=snippet",json.dumps({"snippet":{"parentId":a[1],"textOriginal":a[2]}}).encode(),{**h,"Content-Type":"application/json"}); print("已回复")
    elif a[0]=="comment":   # 自己的首条评论：视频公开以后才能发；已经有自己的评论就跳过
        h=H(); guard(h); i=ids()[a[1]]; t=open(a[2]).read().strip(); J={**h,"Content-Type":"application/json"}
        if any(x["snippet"]["topLevelComment"]["snippet"].get("authorChannelId",{}).get("value")==CID for x in http("GET",API+"youtube/v3/commentThreads?part=snippet&maxResults=100&videoId="+i,None,h).get("items",[])): print("已经有自己的首条评论，跳过",a[1])
        else: http("POST",API+"youtube/v3/commentThreads?part=snippet",json.dumps({"snippet":{"videoId":i,"channelId":CID,"topLevelComment":{"snippet":{"textOriginal":t}}}}).encode(),J); print("已发首条评论",a[1],len(t),"字")
    elif a[0]=="bonus":   # 短片公开当天发自己的“加分题”首评，第二天在下面回复答案（en/b3/bonus.py）；各 50，发过的不重发。可以点名：bonus s76
        h=H(); guard(h); sys.path.insert(0,D+"/b3"); from bonus import B; I=ids(); J={**h,"Content-Type":"application/json"}; K={I[n]:n for n in (a[1:] or B) if n in I and n in B}; L=list(K); V=[]
        utc=lambda t: calendar.timegm(time.strptime(t[:19],"%Y-%m-%dT%H:%M:%S")); own=lambda z: z["snippet"].get("authorChannelId",{}).get("value")==CID
        for j in range(0,len(L),50): V+=http("GET",API+"youtube/v3/videos?part=status,snippet&id="+",".join(L[j:j+50]),None,h)["items"]
        F=[I[n] for n in I if n[0]!="s"]; film=""; U=[]      # 长视频当天和第二天：首评末尾提一句今天的长片（只写片名，没有链接）
        for j in range(0,len(F),50): U+=http("GET",API+"youtube/v3/videos?part=status,snippet&id="+",".join(F[j:j+50]),None,h)["items"]
        for v in U:
            p=v["status"].get("publishAt") or (v["snippet"]["publishedAt"] if v["status"]["privacyStatus"]=="public" else None); d=(utc(p)-time.time())/3600 if p else 99
            if -30<d<10: film="\n\n🎬 "+(f"Today at {p[11:16]} UTC on this channel: " if d>0 else "New on this channel: ")+v["snippet"]["title"]
        film and print("首评末尾：",film.strip())
        for v in V:
            i=v["id"]; n=K[i]; q,an=B[n]
            if v["status"]["privacyStatus"]!="public" or not a[1:] and time.time()-utc(v["snippet"]["publishedAt"])>6*86400: continue
            T=[x for x in http("GET",API+"youtube/v3/commentThreads?part=snippet,replies&maxResults=100&videoId="+i,None,h).get("items",[]) if own(x["snippet"]["topLevelComment"])]
            if not T: http("POST",API+"youtube/v3/commentThreads?part=snippet",json.dumps({"snippet":{"videoId":i,"channelId":CID,"topLevelComment":{"snippet":{"textOriginal":q+film}}}}).encode(),J); print("已发加分题",n); continue
            x=next((x for x in T if x["snippet"]["topLevelComment"]["snippet"]["textOriginal"][:40]==q[:40]),None)
            if not x or not an or time.time()-utc(x["snippet"]["topLevelComment"]["snippet"]["publishedAt"])<20*3600: print("还不用动",n); continue
            R_=http("GET",API+"youtube/v3/comments?part=snippet&maxResults=100&parentId="+x["id"],None,h).get("items",[])
            if any(own(y) for y in R_): print("答案已经发过",n); continue
            http("POST",API+"youtube/v3/comments?part=snippet",json.dumps({"snippet":{"parentId":x["id"],"textOriginal":an}}).encode(),J); print("已回答案",n,"| 别人的回复",len(R_))
    elif a[0]=="retention": retention(a[1])
    elif a[0]=="status": h=H(); guard(h); print(json.dumps(video(h,a[1]),ensure_ascii=False,indent=1))
    elif a[0] in("public","schedule"):
        h=H(); guard(h); N=a[1::2] if a[0]=="schedule" else a[1:2]   # schedule 可以一次改多支：名字 时间 名字 时间 …
        for q,ep in enumerate(N):
            v=video(h,ep)
            if v["status"]["privacyStatus"]=="public": print("已经公开，不动",ep); continue
            if v["status"]["uploadStatus"]!="processed": print("还没处理完：",ep,v["status"]["uploadStatus"]); continue
            s={k:v["status"][k] for k in("license","embeddable","publicStatsViewable","selfDeclaredMadeForKids") if k in v["status"]}; s.update(privacyStatus="public",containsSyntheticMedia=False)
            if a[0]=="schedule": s.update(privacyStatus="private",publishAt=a[2+2*q])
            http("PUT",API+"youtube/v3/videos?part=status",json.dumps({"id":v["id"],"status":s}).encode(),{**h,"Content-Type":"application/json"})
            for _ in range(6):   # 刚写进去的时间要过一两秒才读得到
                r=video(h,ep)["status"]; ok=r["privacyStatus"]=="public" if a[0]=="public" else r.get("publishAt","")[:16]==a[2+2*q][:16]
                if ok: break
                time.sleep(1.5)
            print("" if ok else "!! 没改成，请查",ep,r["privacyStatus"],r.get("publishAt",""),"https://youtu.be/"+v["id"],flush=True); ok and a[0]=="schedule" and mark(ep,a[2+2*q])
    elif a[0]=="hold":   # hold 名字…：还没公开的视频取消定时，先压着当储备；已经公开的不动
        h=H(); guard(h); K={ids()[e]:e for e in a[1:] if e in ids()}; L=list(K); J={**h,"Content-Type":"application/json"}
        look=lambda: {v["id"]:v["status"] for j in range(0,len(L),50) for v in http("GET",API+"youtube/v3/videos?part=status&id="+",".join(L[j:j+50]),None,h)["items"]}
        for i,t in look().items():
            if t["privacyStatus"]!="private": print("已经公开，不动",K[i]); continue
            if t.get("publishAt"): http("PUT",API+"youtube/v3/videos?part=status",json.dumps({"id":i,"status":{**{k:t[k] for k in("license","embeddable","publicStatsViewable","selfDeclaredMadeForKids") if k in t},"privacyStatus":"private","containsSyntheticMedia":False}}).encode(),J)
        for _ in range(6):   # 读回来再确认：PUT 的回答里还会带着旧时间，要过几秒才读得到新的
            time.sleep(2); R=look()
            if not any(t["privacyStatus"]=="private" and t.get("publishAt") for t in R.values()): break
        for i,t in R.items():
            if t["privacyStatus"]=="private" and not t.get("publishAt"): mark(K[i]); print("已压下",K[i])
            elif t["privacyStatus"]=="private": print("!! 还有定时，请查",K[i],t["publishAt"])
    elif a[0]=="private":   # private 名字…：已经公开的视频改成私享。只在频道主人点名要求时用
        h=H(); guard(h); K={ids()[e]:e for e in a[1:]}; L=list(K); J={**h,"Content-Type":"application/json"}
        look=lambda: {v["id"]:v["status"] for v in http("GET",API+"youtube/v3/videos?part=status&id="+",".join(L),None,h)["items"]}
        for i,t in look().items():
            if t["privacyStatus"]!="private": http("PUT",API+"youtube/v3/videos?part=status",json.dumps({"id":i,"status":{**{k:t[k] for k in("license","embeddable","publicStatsViewable","selfDeclaredMadeForKids") if k in t},"privacyStatus":"private","containsSyntheticMedia":False}}).encode(),J)
        for _ in range(6):
            time.sleep(2); R=look()
            if all(t["privacyStatus"]=="private" for t in R.values()): break
        for i,t in R.items(): ok=t["privacyStatus"]=="private"; ok and mark(K[i]); print("已设为私享" if ok else "!! 还是 "+t["privacyStatus"],K[i])
    elif a[0]=="sync":
        h=H(); guard(h); m=meta(a[1]); b={"id":ids()[a[1]],"snippet":{"title":m["title"],"description":m["description"],"tags":m["tags"],"categoryId":"27","defaultLanguage":"en","defaultAudioLanguage":"en"}}
        http("PUT",API+"youtube/v3/videos?part=snippet",json.dumps(b).encode(),{**h,"Content-Type":"application/json"}); print("已更新",a[1])
    elif a[0]=="stats": stats()
    elif a[0]=="channel":
        h=H(); guard(h); w=json.load(open(D+"/channel.json")); get=lambda:http("GET",API+"youtube/v3/channels?part=brandingSettings&id="+CID,None,h)["items"][0]["brandingSettings"]; b=get(); n=json.loads(json.dumps(b)); tr=w.get("trailer")   # 新频道还没有预告片
        n["channel"].update(description=w["description"],keywords=w["keywords"],**({"unsubscribedTrailer":ids()[tr]} if tr else {})); d=[k for k in n["channel"] if n["channel"][k]!=b["channel"].get(k)]; print("要改的：",d or "没有，已经一致")
        if d and a[1:]==["go"]:   # 其余设置（名称、横幅等）按读到的原样写回：漏掉的会被 YouTube 清空
            if tr and video(h,tr)["status"]["privacyStatus"]!="public": sys.exit("预告片还没公开，先不改")
            http("PUT",API+"youtube/v3/channels?part=brandingSettings",json.dumps({"id":CID,"brandingSettings":n}).encode(),{**h,"Content-Type":"application/json"})
            for _ in range(5):   # YouTube 过几十秒才读得到新内容
                r=get(); bad=[k for k in n["channel"] if r["channel"].get(k)!=n["channel"][k]]
                if not bad: break
                time.sleep(10)
            print("已更新；读回来不一样的：",bad or "没有","| 横幅","还在" if bool(r.get("image"))==bool(b.get("image")) else "不见了，请查")
    elif a[0]=="banner":   # banner 图片（2560×1440，6 MB 以内）：先传图 50，再写进频道设置 50；其余设置按读到的原样写回
        h=H(); guard(h); d=open(a[1],"rb").read(); d[:4]==b"\x89PNG" or sys.exit("要 PNG"); len(d)<6e6 or sys.exit("图片超过 6 MB"); u=http("POST",API+"upload/youtube/v3/channelBanners/insert?uploadType=media",d,{**h,"Content-Type":"image/png"})["url"]; get=lambda:http("GET",API+"youtube/v3/channels?part=brandingSettings&id="+CID,None,h)["items"][0]["brandingSettings"]; n=get(); n.setdefault("image",{})["bannerExternalUrl"]=u
        http("PUT",API+"youtube/v3/channels?part=brandingSettings",json.dumps({"id":CID,"brandingSettings":n}).encode(),{**h,"Content-Type":"application/json"}); time.sleep(5); r=get(); print("横幅已换" if r.get("image",{}).get("bannerExternalUrl") else "!! 读回来没有横幅，请查","| 说明还在" if r["channel"].get("description")==n["channel"].get("description") else "!! 说明变了，请查")
    else: sys.exit(__doc__)
if __name__=="__main__":
    if len(sys.argv)<2: sys.exit(__doc__)
    try: main(sys.argv[1:])
    finally: os.path.exists(C+"/token.json") and print(f"[本频道今日额度约 {used()}/1,000]",file=sys.stderr)
