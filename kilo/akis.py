# Kilo filminin ortak zaman çizelgesi: hangi kare hangi çizerden gelir
import json,os
_D=os.path.dirname(os.path.abspath(__file__));J=json.load(open(f'{_D}/../on/ses/kilo.json'));KEL,SAT,BAS=J['kelime'],J['satir'],J['bas'];FPS=30;SURE=J['son'];TOP=round(SURE*FPS)
at=lambda L,k=0:KEL[SAT[L]+k][1]+BAS
# (başladığı satır, çizer, sahne)  b: Blender, c: C++ motoru, k: baskı
SAHNE=[(0,'b','depo'),(2,'b','zarf'),(4,'k','kupur'),(7,'b','kantar'),(10,'c','tir'),(12,'c','say'),(14,'c','ay'),(17,'b','altin'),(19,'c','alti'),(20,'k','maas'),(25,'c','ev'),(29,'c','sehir')]
BK=[0]+[round((at(L)-.06)*FPS) for L,_,_ in SAHNE[1:]]+[TOP]
ARALIK=[(BK[i],BK[i+1],c,s) for i,(_,c,s) in enumerate(SAHNE)]
kareler=lambda c:[i for a,b,q,_ in ARALIK if q==c for i in range(a,b)]
# hesaplar
P=826e9;ADET=P/200;TON=ADET*1.13/1e6;TIR=TON/25;YIL=ADET/86400/365.25;KM=ADET*.16/1000;EV=P/5.5e6
assert ADET==4.13e9 and round(TON)==4667 and round(TIR)==187 and round(YIL)==131 and round(KM)==660800 and round(EV/1e3)==150
assert round(100*ADET/4.461e9)==93 and round(P/12/6856151)==10040 and 36521+10040==46561 and 134<P/6138/1e6<137 and 384400<KM<2*384400 and round((KM-384400)/384400*100)==72
if __name__=='__main__':
    for a,b,c,s in ARALIK:print(a,b,c,s,round((b-a)/30,1))
    print({c:len(kareler(c)) for c in 'bck'})
