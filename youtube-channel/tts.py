"""tts.py en/epNN（英文）或 epNN（中文存档）：逐段配音（已有的跳过）。剩余额度低于 2000 时拒绝，见 CHANNEL.md。"""
import json,base64,subprocess,os,sys
sys.exit("已停用：主人要求本频道不用 ElevenLabs，请用 tts_local.py")
A="https://api.elevenlabs.io/v1/"
def curl(*a): return json.loads(subprocess.run(["curl","-sS","-m","120",*a],capture_output=True,text=True).stdout)
ep=sys.argv[1]; V="TX3LPaxmHKxFdv7VOQHJ" if ep.startswith("en/") else "MI36FIkp9wRP7cpWKPTl"  # 英文 Liam / 中文 Evan Zhao；中文勿换掉 eleven_v3
sc=json.load(open(f"{ep}/script.json")); os.makedirs(f"{ep}/audio",exist_ok=True)
q=curl(A+"user/subscription"); left=q["character_limit"]-q["character_count"]; print("剩余额度",left)
if left<2000: sys.exit("额度不足 2000，不生成")
for k,t in sc:
    f=f"{ep}/audio/{k}"
    if os.path.exists(f+".mp3"): continue
    d=curl(A+f"text-to-speech/{V}/with-timestamps","-H","content-type: application/json","-d",json.dumps({"text":t,"model_id":"eleven_v3","voice_settings":{"stability":.5,"similarity_boost":.75}}))
    if "audio_base64" not in d: sys.exit(str(d)[:500])
    assert len(d["alignment"]["characters"])==len(t),k
    json.dump(d["alignment"],open(f+".json","w"),ensure_ascii=False); open(f+".mp3","wb").write(base64.b64decode(d["audio_base64"]))
