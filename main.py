import json,os,re
from glob import glob
M=dict(h="yay",s="hug",t="nap",a="safe",e="hype",l="visit",b="game")
w=re.compile(r"[^\W_]+").findall
n=lambda t:[x for x in w(t) if x!="I" and x[0].isupper()]
os.makedirs("/output",exist_ok=True)
for p in glob("/input/*.in"):
  d=json.load(open(p,"rb"))
  g,m,h,s=d["name"],d["mood"],d["history"],d["message"]
  t={x.lower() for x in w(s) if len(x)>2}
  r=[*dict.fromkeys(x for u in h if u[:6]=="user: "
    and t&{y.lower() for y in w(u[6:])}
    for x in n(u[6:]) if x not in w(g))]
  q=" ".join([g+",","vent" if m=="angry" else M[m[0]],"dear",*r])+"."
  open(f"/output/{p[7:-3]}.out","w").write(json.dumps(
    {"reply":q,"remember":[*dict.fromkeys(n(s))]})+"\n")
