import json,base64,subprocess,os,sys
V="MI36FIkp9wRP7cpWKPTl"  # Evan Zhao, 北京普通话
sc=json.load(open("script.json")); tl={}
only=sys.argv[1:]
for i,(k,t) in enumerate(sc):
    if only and k not in only: continue
    f=f"audio/{k}.mp3"
    if os.path.exists(f): continue
    body={"text":t,"model_id":"eleven_multilingual_v2","voice_settings":{"stability":.5,"similarity_boost":.75,"speed":1.05},
      "previous_text":sc[i-1][1] if i else None,"next_text":sc[i+1][1] if i+1<len(sc) else None}
    r=subprocess.run(["curl","-sS","-m","90",f"https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps","-H","content-type: application/json","-d",json.dumps(body)],capture_output=True,text=True)
    d=json.loads(r.stdout)
    if "audio_base64" not in d: sys.exit(r.stdout[:500])
    open(f,"wb").write(base64.b64decode(d["audio_base64"]))
    json.dump(d["alignment"],open(f"audio/{k}.json","w"),ensure_ascii=False)
