"""Charig CR 等, BMJ 1986;292:879-882。甲=开放手术，乙=经皮肾镜取石。"""
A=dict(小=(81,87),大=(192,263)); B=dict(小=(234,270),大=(55,80)); q=lambda x:x[0]/x[1]
T=lambda X:(sum(v[0] for v in X.values()),sum(v[1] for v in X.values()))
if __name__=="__main__":
    v=[round(100*z) for z in (q(A["小"]),q(B["小"]),q(A["大"]),q(B["大"]),q(T(A)),q(T(B)),(q(A["小"])+q(A["大"]))/2,(q(B["小"])+q(B["大"]))/2)]
    print(v,T(A),T(B)); assert v==[93,87,73,69,78,83,83,78] and T(A)[1]==T(B)[1]==350
