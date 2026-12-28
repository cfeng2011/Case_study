"""英文版头像与横幅。"""
from enlib import *
B=os.path.dirname(os.path.abspath(__file__))+"/brand"; os.makedirs(B,exist_ok=True); bg=skia.Color(0x10,0x18,0x2B)
s=surf(1024,1024); c=s.getCanvas(); c.clear(skia.Color(0xFF,0xC8,0x3D)); logo(c,512,532,4.6); png(s,B+"/avatar.png")  # 黄色铺满：手机上只有 32–48 像素，圆形裁切后烧瓶仍看得清
s=surf(2560,1440); c=s.getCanvas(); c.clear(bg)
for x in np.cumsum(np.random.default_rng(3).exponential(150,40)): line(c,x,1010,x,1050,DIM,.6,5)
line(c,0,1030,2560,1030,DIM,.6,5); logo(c,800,720,1.15); text(c,"Gut vs Math",980,735,140,FG,1,900,"l"); text(c,"Guess first. Then check.",985,820,56,DIM,1,500,"l"); png(s,B+"/banner.png")
