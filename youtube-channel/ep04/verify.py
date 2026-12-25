import numpy as np
sick=100000//1000; well=100000-sick; tp=sick*.99; fp=well*.01; p=tp/(tp+fp); q=.001*.99**2/(.001*.99**2+.999*.01**2)
print(sick,well,tp,fp,p,1/p,q); assert (sick,well,round(tp),round(fp))==(100,99900,99,999) and round(p*100)==9 and round(1/p)==11 and round(q*100)==91
r=np.random.default_rng(42); s=r.random(20_000_000)<.001; a=np.where(s,.99,.01); t1=r.random(s.size)<a; t2=r.random(s.size)<a
print("模拟",s[t1].mean(),s[t1&t2].mean()); assert abs(s[t1].mean()-p)<.003 and abs(s[t1&t2].mean()-q)<.01
