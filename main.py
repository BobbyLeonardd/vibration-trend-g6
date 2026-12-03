import json,os
from statistics import median as M
I=os.getenv("MAKEFUN_INPUT_DIR","/input");O=I[:-5]+"output"
for f in os.listdir(I):
 d=json.load(open(I+"/"+f));v=d["values"];t=d["timestamps"];n=len(v);k=n//5or 4;p=max(v)
 a=[t[i]for i in range(n)if v[i]>.1*p];b=M([x for x in v[:k]if x>.1*p]+v[:1]);q=M(v[-k:])/b
 L="insufficient_data"if n<15or len(a)<15or a[-1]-a[0]<14 else"no_change"if q<1.15 else"spike_recovery"if q<2and p>2*b else"sustained_rise"if q>5 else"step_stable"
 o=([i for i in range(n-4)if min(v[i:i+5])>b*1.15]+[0])[0]
 if L[1]in"ptu"and(not o or o<6 or t[-1]-t[o]<12):L="insufficient_data"
 json.dump({"label":L,"onset_time":t[o]if L[1]in"ptu"else None},open(O+"/"+f[:-2]+"out","w"))
