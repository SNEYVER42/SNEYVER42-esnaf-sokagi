def e_marti():
    deniz(0,D,.045);ek(0,nr(f(g(D),45,130)),.03)
    marti(.3,.05,1,2);cirp(at(0,4)-.3,at(0,4)+.4,.08,8);vis(at(0,4),.25,.09);marti(at(1),.12,1,1);adim(at(2),at(2)+1.6);cirp(at(2,8)-.1,at(2,8)+.8,.08,8);vis(at(2,8)+.35,.25,.08);kagit(at(3,4),.5,.05);cirp(at(3,7),at(3,7)+1.2,.07,9);marti(at(3,7)+.3,.07,1.15,2)
    vis(at(4),.35,.10,300,2500);tok(at(4)+.3,210,.09);tok(at(4,3),150,.07);gicir(at(4,4),.4,.03);citir(at(4,6),.10);ugul(at(5),at(5)+1.2,.02);tok(at(6,1),240,.08);citir(at(7)+.5,.09);citir(at(7,4),.12);citir(at(7,6),.12)
    for i in range(6):tok(at(9)+i*.6,1100,.035,60,.08)
    damla(at(9,4),.05);cirp(at(10)-.15,at(10)+1.2,.09,8);marti(at(10)+.2,.12,1.1,3)
    for i in range(7):vis(at(11,4)+i*.27,.16,.035,1500,5000)
    pop(at(11,9)+.4);horul(at(12),.06);horul(at(12)+1.1,.05);marti(at(13)+1.2,.02,.8);citir(at(14)+.4,.09);tok(at(14,5)+.5,900,.05,30);tok(at(15),110,.14);vis(at(16)+.2,.5,.05,1200,4000);bitis(at(16)+.55,.07)
def e_sivri():
    cirit(0,D,.007);ek(0,nr(f(g(D),60,220)),.012)
    vizz(.1,3.0,.05);tok(at(1),900,.09,60,.1);tok(at(1,3),700,.09,60,.1);vizz(at(1,4),at(2),.055);vizz(at(2),at(2,3),.05,600);u=T(.12);ek(at(2,3)+.05,nr(f(g(.12),500,5000))*np.exp(-u*45),.30);vizz(at(2,4)+.3,at(3)-.1,.03,640)
    vizz(at(3,4),at(3,5),.05);kut(at(4),.36);ek(at(4),nr(f(g(.12),500,5000))*np.exp(-T(.12)*45),.2);vizz(at(4,4),at(5)-.1,.05,620);kagit(at(5),.6,.06);ruzgar(at(5,5),at(6)-.1,.04,200,700);kagit(at(6),.3,.04);vizz(at(6,2),at(6,4),.06);pop(at(6,4),.12,700);vizz(at(7),at(8)-.1,.035)
    tok(at(8),600,.08,50,.1);ruzgar(at(8)+.1,at(10)-.2,.075,150,700);vizz(at(8,2),at(8,5)-.1,.05,480);tada(at(8,5),.03)
    for i in range(16):tok(at(9)+i*.075,1500,.015,90,.05)
    pop(at(9,2));pop(at(9,3));pop(at(9,4));kagit(at(9,5),.25,.05);pop(at(10),.07);kagit(at(10,3),.6,.05);kagit(at(10,6),.4,.05);horul(at(12),.02);vizz(at(13),at(14)-.05,.045);vizz(at(14)-.05,D-.05,.10,540,.12)
def e_kilo():
    v=T(D);ek(0,nr(f(g(D),50,200)),.010);ruz=lambda a,b,k:ruzgar(a,b,k,90,420)
    dm=lambda t,k=.16:(tok(t,92,k,20,.35),ek(t,nr(f(g(.10),300,3200))*np.exp(-T(.10)*60),k*.35))
    def gec(t):kagit(t,.6,.05);vis(t,.6,.022,200,1500);tok(t+.62,120,.09,24,.3)
    def motor(a,b,k=.05,h=46):d=b-a;w=T(d);y=np.sign(osc(h*(1+.03*np.sin(w*3)),d))+.6*osc(h*2.02,d)+.8*g(d);ek(a,nr(f(y,40,420))*(.75+.25*np.sin(2*np.pi*h/4*w))*np.minimum(1,w/.25)*np.minimum(1,(d-w)/.25),k)
    def korna(t,k=.05):d=.55;w=T(d);ek(t,nr(f(sum(np.sign(osc(h,d)) for h in(233,277,349)),180,1800))*np.minimum(1,w/.03)*np.minimum(1,(d-w)/.12),k)
    # depo ve zarf
    tok(.12,180,.10,24,.25);kagit(.3,.4,.03);ruz(0,at(4)-.4,.022);vis(at(1)-.6,1.9,.05,200,1800);kut(at(1,4)+.35,.22);dm(at(2)-.05,.10);kagit(at(2)+.15,.35,.04);dm(at(2,3)-.05,.14)
    # banknot
    gec(at(4)-.35);dm(at(4,1),.12);[tok(q,r.uniform(900,1300),.015,70,.07) for q in np.arange(at(5)+.05,at(5,5)+.15,.045)];dm(at(5,5)-.02,.16);gec(at(6)-.35);[tok(q,r.uniform(700,1000),.012,80,.05) for q in np.arange(at(6)+.35,at(6,4)+.2,.022)];dm(at(6,3)-.05,.10);dm(at(6,4)-.05,.17)
    # kantar
    vis(at(7),.7,.03,150,900);kut(at(8)+.55,.42);gicir(at(8)+.62,.5,.02,300);[tok(q,1250,.013,70,.05) for q in np.arange(at(8)+.35,at(9,5),.06)];ding(at(9,5),988,.05,1.3)
    # tırlar
    motor(at(10)-.1,at(12)-.1,.050);vis(at(10)+.2,1.2,.03,120,700);vis(at(10)+1.9,1.2,.03,120,700);korna(at(10,6)-.05,.045);dm(at(10,6)-.05,.12);ruz(at(11)-.1,at(12),.030);dm(at(11,3)-.05,.13)
    # sayma: saat hızlanır
    a,b=at(13,3),at(13,7)+.25;q=at(12)
    while q<b:tok(q,1500 if int(q*4)%2 else 1200,.022,90,.05);q+=.5 if q<a else max(.05,.5-.6*(q-a))
    cirp(at(12),b,.018,7);[kagit(z,.12,.014) for z in np.arange(at(12)+.2,b,.45)];ding(b,784,.05,1.6);dm(b,.12)
    # Ay
    w=T(at(17)-at(14));ek(at(14)-.05,(osc(110,len(w)/SR)+.7*osc(165.3,len(w)/SR)+.4*osc(220.7,len(w)/SR))[:len(w)]*np.sin(np.pi*w/w[-1])**.7,.012);vis(at(15)-.4,at(16)-at(15)+.5,.035,400,4200);dm(at(15)-.05,.10);ding(at(16,1),1319,.05,1.6);vis(at(16,2),1.6,.028,400,3600)
    # altın
    dm(at(17)-.02,.08);[ding(at(17,2)+i*.16,h,.022,1.1) for i,h in enumerate([1568,1976,2349])];dm(at(18,1)-.05,.14);[(vis(at(19)+.0+.13*i,.25,.025,150,900),tok(at(19)+.34+.13*i,95,.07,22,.25)) for i in range(6)];motor(at(19)-.1,at(20)-.1,.035);korna(at(19,3)+.1,.03)
    # maaş
    gec(at(20)-.35);[tok(at(20,1)+.045*i,620+r.uniform(-80,80),.016,60,.08) for i in range(26)];dm(at(21)+.10,.14);dm(at(21,6)-.05,.09);[tok(at(21,7)+.10+i*.085,520,.030,50,.10) for i in range(12)];gec(at(22)-.35);[kagit(at(22,1)+i*.03,.05,.014) for i in range(50)];dm(at(22,4)-.08,.17);ding(at(22,4),1175,.02,1.2)
    gec(at(23)-.35);vis(at(23)-.1,.9,.03,150,900);dm(at(23,3)-.05,.12);vis(at(24),.45,.03,300,1500);dm(at(24)+.38,.15);[tok(at(24,2)+i*.055,1000+40*i,.018,60,.07) for i in range(19)];dm(at(24,2)+1.0,.17);ding(at(24,2)+1.02,1175,.03,1.5)
    # ev ve şehir
    kus(at(25),at(27)-.1,.016);pop(at(25)+.05,.09,300);dm(at(26,3)-.05,.12);ding(at(25)+1.15,1568,.03,1.);vis(at(27)-.15,1.7,.05,250,2200);dm(at(27,1)-.05,.14);ugul(at(28),at(29),.016);dm(at(28,5)-.05,.13)
    ruz(at(29)-.1,at(32),.026);dm(at(30,2)-.05,.13);ugul(at(31)-.1,at(32)-.1,.022);kut(at(32)-.06,.16);cirit(at(32),D-.2,.006);[ding(at(32,4)+r.uniform(0,1.5),r.choice([1319,1568,1760,2093]),.008,.7) for _ in range(22)];dm(at(32,4)-.05,.12);kut(at(33)-.02,.30);ding(at(33,2)+.1,440,.03,1.9)
EF={k[2:]:v for k,v in dict(globals()).items() if k.startswith('e_')}
def e_horoz():
    cirit(0,at(2)-.2,.008);horoz(.35,.15);horoz(at(0,2),.10);tok(at(0,5),1100,.03,60,.08);kagit(at(1),.35,.06);horoz(at(1,3)-.1,.07,.98);pop(at(1,4)+.3,.05);horoz(at(1,7)-.1,.09,1.02);adim(at(2),at(2,2),2.6);kus(at(2),at(3)-.2,.02);kagit(at(3),.7,.07);adim(at(3),at(3)+1,2,.03);pop(at(3,5)+.8,.04,900)
    kut(at(4)+.1,.10);horoz(at(4,2)-.05,.17,1.0);cirp(at(4,2),at(4,2)+.8,.05);[tok(at(4,3)+i*.5,1500 if i%2 else 1250,.05,60,.08) for i in range(8)];ugul(at(5),at(5,6)-.2,.03);tavuk(at(5,2),.05);horoz(at(5,8),.13,.72);tok(at(5,11),240,.05)
    ding(at(6),660,.05);tavuk(at(6,2)+.2,.04,2);horoz(at(7,1),.24,.70);gicir(at(8),.4,.03)
    for i in range(9):tok(at(8,2)+i*.17,260,.07,34,.15)
    for i in range(7):vis(at(8,6)+i*.2,.15,.03,300,1200)
    horul(at(9),.05);horul(at(9)+1.3,.05);horoz(at(9,7),.05,.72);[tok(at(9,9)+.1+i*.12,190,.06,30,.15) for i in range(4)];[tok(at(9,11)+i*.06,1900,.02,60,.06) for i in range(12)];vis(at(10),.2,.06);ding(at(10,3),300,.09);[pop(at(11)+i*.14,.04,700) for i in range(9)];cirit(at(12),D,.008);[tok(at(12)+.4+i*.17,190,.12,24,.2) for i in range(4)];horoz(at(13,6),.10);bitis(at(13,6)+.95,.06)
def e_kapi():
    adim(.1,1.2,2.6);adim(at(0,3),at(0,5),3);gicir(at(0,5),.6,.05,300);kapi(at(0,8)-.02,.42);ding(at(1),1900,.05);pop(at(1,2),.06);pop(at(1,4),.06,300);kut(at(2)+.3,.26);kut(at(2,2)+.2,.26);tok(at(2,3),130,.12);[ding(at(2,5)+i*.17,1500+i*200,.02,.3) for i in range(4)];tok(at(3)+.3,340,.07);[tok(at(3,7)+i*.16,420,.05,40,.12) for i in range(5)];kus(at(3,4),at(5)-.2,.025);adim(at(4),at(4,2),4.4,.06);vis(at(5),.4,.03);ding(at(5,1),1900,.05);ding(at(5,1)+.2,1700,.04);adim(at(6),at(6)+.9,7,.06);ugul(at(6),at(7)-.1,.035);tok(at(7,2),900,.06,20);pop(at(7,6),.05);adim(at(8),at(8)+.9,2.6);tok(at(8)+.95,140,.12);ek(at(8,4),nr(f(g(.7),500,1500)*np.abs(np.sin(2*np.pi*5*T(.7)))),.03)
    for i in range(3):tok(at(8,5)+i*(at(9)-at(8,5))/3.2,1100,.06,60,.08)
    tok(at(9)-.25,1600,.10,50,.1);gicir(at(9)-.2,.35,.04,330);pop(at(9,6),.10,240);adim(at(10),at(10,2),5,.06);kagit(at(10,3),.4,.06);tok(at(10,5),220,.05);ugul(at(10,5),at(11),.03);adim(at(11),at(11)+1,2.4);adim(at(11,2),at(11,2)+.9,6,.05);tada(at(11,4),.03);pop(at(12,2),.08,300);kagit(at(13),.3,.05);kapi(at(14)-.02,.46);bitis(at(14)+.75,.06)
def e_iglo():
    ruzgar(0,at(8),.075);ruzgar(at(8),D,.018);ek(0,nr(f(g(at(3)),600,1500))*(.5+.5*np.sin(T(at(3))*1.3)),.02);[tok(at(0)+.2+i*.08,1500,.012,90,.05) for i in range(20)];tok(at(0,3),240,.06);vis(at(1,2),.6,.09,300,1800);[tok(at(2)+i*.24,170,.09,26,.2) for i in range(5)];vis(at(2,4),.6,.10,300,1800);[tok(at(3)+i*.22,170,.08,26,.2) for i in range(4)];vis(at(3,3),1.0,.05,1200,5000);tok(at(4)+.5,120,.12);kut(at(4,4),.30);kut(at(4,5),.22);[tok(at(5)+i*.3,180+i*4,.08,26,.2) for i in range(14)];pop(at(5,8),.05);kut(at(5,10)-.2,.12);tada(at(5,10),.03);ruzgar(at(6),at(7),.05,300,1500);[citir(at(7)+i*.35,.05) for i in range(6)];ding(at(7,3),523,.04);citir(at(8),.06);damla(at(8,2),.05,1200);tada(at(9),.05)
    adim(at(10,2),at(10,2)+1,5,.03);pengu(at(10,3),.07);pengu(at(10,6),.05,1.1);adim(at(11),at(11)+1,5,.03);pengu(at(11,1),.06,.9);[pengu(at(11,4)+i*.12+r.uniform(0,.05),.035,r.uniform(.8,1.3)) for i in range(16)];ding(at(11,7),660,.04);pop(at(12),.04,600);ding(at(13),700,.03);ding(at(13,3),350,.05);vis(at(14,3),.3,.03);gicir(at(15)+.1,1.0,.05,900);ek(at(15)+.9,nr(f(np.sign(osc(np.linspace(300,1500,int(.5*SR)),.5)),900,5000)),.03);bitis(at(15)+1.6,.05)
def e_kanepe():
    ugul(0,at(1)-.2,.012);pop(.2,.08,250);ding(at(0,1),1700,.07);kus(at(0,2),at(1)-.2,.015);vis(at(0,2),1.0,.03);[tok(at(1)+i*.35,1000,.03,60,.1) for i in range(3)];citir(at(1,3),.08,3);tada(at(1,6),.04);tok(at(2),130,.10);[pop(at(2,4)+i*.2,.06,500+i*120) for i in range(3)];gicir(at(3),.7,.05,260);kut(at(3,2),.18);kut(at(3,3)+.55,.30);gicir(at(3,6),.5,.05,300);tok(at(3,6)+.45,280,.12);adim(at(4),at(4,3),3,.04);kut(at(4,4)-.05,.34);ek(at(4,4)+.05,nr(f(np.sign(osc(520*(1-.3*T(.5)),.5)),500,2400))*np.exp(-T(.5)*3),.05)
    for i in range(12):tok(at(5)+i*.22+r.uniform(0,.08),1300,.03,70,.08)
    ding(at(5,8),440,.04);vis(at(5,10),1.0,.035);tada(at(6),.05);gicir(at(7),.5,.03);kut(at(8),.34);gicir(at(8,5),.6,.06,230);gicir(at(8,7),.6,.06,200);ugul(at(9),at(10)-.1,.045);cirit(at(10),at(11)-.2,.006);tok(at(10,2),110,.12);tok(at(10,4),1400,.04,40,.2);citir(at(10,7),.07,8);pop(at(11),.06);ding(at(11,3),900,.04);tok(at(11,5),120,.14);adim(at(12),at(12)+1,2.2);ruzgar(at(12,3),at(12,6)-.1,.03);tok(at(12,8),110,.12);ugul(at(12,6),D,.012);gicir(at(13,5),.7,.06,240);kut(at(13,5)+.8,.2);bitis(at(13,5)+1.0,.05)
def e_kale():
    kus(0,at(1)-.2,.02);ugul(0,at(4)-.3,.05,200,900);tavuk(.2,.05,3);gicir(at(1),.7,.05,200);[kut(at(1,2)+.15+i*.42,.34) for i in range(3)];[tok(at(1,4)+i*.2,150,.10,26,.2) for i in range(7)];tok(at(2)+.4,330,.10);tok(at(2)+.55,300,.08);gicir(at(2,2),.5,.03);tok(at(2,3)+.6,330,.10);su_(at(3),1.4,.10);[su_(at(3,3)+i*.4,.4,.05) for i in range(3)];tavuk(at(4)+.7,.05,2)
    cirit(at(5),at(9)-.2,.008);[tok(at(5,6)+i*.42,620,.09,40,.15) for i in range(12) if at(5,6)+i*.42<at(6)-.1];tok(at(6)+.8,700,.06,14,.6);damla(at(6,5),.05);[damla(at(7)+i*.09,.05,900) for i in range(9)];ding(at(7),880,.05);[tok(at(8)+i*.3,420,.08,40,.15) for i in range(4)];kut(at(8,3)-.1,.15);tavuk(at(8,3)+.3,.05,2);[tok(at(8,7)+i*.12,150,.10,26,.2) for i in range(6)];[ding(at(9)+i*.4,500+i*70,.025,.6) for i in range(3)];tok(at(9,3),240,.05);vis(at(10),.7,.05,200,900);adim(at(10,3),at(10,5),1.6,.05);ding(at(11,2),1800,.05);tok(at(11,4),130,.10);ding(at(11,6),660,.04);tavuk(at(12)+.9,.05,2);ek(at(12,6),nr(f(g(.35),150,700)*np.abs(np.sin(2*np.pi*4*T(.35)))),.05);tavuk(at(13,2)+.45,.10,4);pop(at(14,2),.05);tavuk(at(14,5),.05,2);tavuk(at(14,5)+1.5,.05,2);tavuk(at(14,5)+2.6,.12,5)
def e_karpuz():
    kus(0,D,.010);v=T(D);ek(0,np.sin(2*np.pi*5200*v)*(np.sin(2*np.pi*27*v)>0)*(.4+.6*(np.sin(2*np.pi*.23*v)>-.3)),.0035);keci(.5,.05);pop(at(0,6),.07);tok(at(1),130,.12);vis(at(1,2),1.2,.025);su_(at(2),.8,.12);ding(at(2,2),1300,.05);su_(at(2,4),1.2,.09);su_(at(3),1.0,.06);keci(at(3)+.9,.11);citir(at(4),.08);citir(at(4)+.4,.08);tok(at(4)+1,110,.10);ding(at(4,4),700,.03);keci(at(4,7),.10,.6,1.1);[citir(at(4,10)+i*.14,.09) for i in range(4)];gicir(at(5),.9,.05,230);citir(at(5,3),.09);kut(at(5,3)+.7,.15);su_(at(5,3)+.8,.6,.10);pop(at(6,2),.07,500);[damla(at(6,6)+i*.33,.05,800) for i in range(8)];tok(at(7),200,.10,12,.7);tok(at(7,4)+.7,260,.10,12,.6);vis(at(7,8),.8,.06,1500,6000);su_(at(7,10),.9,.09);vis(at(8,3),1.6,.03,400,1600);ding(at(8,8),1500,.04);ding(at(8,8)+.2,2000,.03);tada(at(9),.05);tok(at(9,1)+.1,900,.05,50,.1);tok(at(10,3),230,.09,14,.5);[tok(at(11)+i*.14,190,.10,24,.2) for i in range(3)];keci(at(12)+.8,.08,.5,.9);tok(at(13)-.05,150,.16);citir(at(13)+.05,.10);citir(at(13,1)+.3,.08);citir(at(13,3)+.3,.09);citir(at(13,3)+.9,.08);keci(at(13,3)+1.2,.08);bitis(at(13,3)+1.3,.05)
EF={k[2:]:v for k,v in dict(globals()).items() if k.startswith('e_')}
def e_ada():
    deniz(0,D,.05);[damla(.3+i*.4,.04) for i in range(4)];marti(at(0,5),.03,1,2);pop(at(0,9),.05,500);vis(at(1),.4,.02);su_(at(1,1),.7,.09);su_(at(1,7),.5,.10);[tok(at(2)+i*.2,150,.08,20,.3) for i in range(5)];vis(at(2),.9,.04,1500,6000);kut(at(2,2)+.75,.22);[tok(at(2,5)+i*.09,900,.03,70,.08) for i in range(14)];[citir(at(3)+i*.3,.05) for i in range(4)];tok(at(3,2),700,.07,14,.6);kagit(at(3,5),.7,.06);tok(at(3,8)+.2,210,.09);ding(at(4),900,.02)
    [damla(at(4,4)+i*.45,.09,700+40*i) for i in range(6)];ding(at(5)+.2,1500,.03);[damla(at(5,5)+.2+i*.14,.05,450) for i in range(4)];tok(at(5,5)+.75,1100,.04,40,.2);[citir(at(6)+i*.35,.05) for i in range(5)];deniz(at(6,4)-.2,at(6,6)-.1,.12);su_(at(6,4)+.4,.9,.08);[tok(at(6,6)+i*.11,300,.06,40,.15) for i in range(9)];u=T(at(8)-at(7)-.1);ek(at(7),nr(f(np.sign(osc(95*(1.08-.12*u/u[-1]),len(u)/SR))*(1+.3*np.sin(2*np.pi*23*u)),90,900))*np.sin(np.pi*u/u[-1])**1.2,.08);[tok(at(8,2)+i*.24,140,.10,20,.3) for i in range(4)];vis(at(8,4),.6,.06,300,1500);ding(at(8,6)+.3,392,.03,1.6);ding(at(8,6)+.7,330,.03,1.6);[su_(at(9)+i*.5,.5,.035) for i in range(3)];tada(at(9,6),.04);su_(at(9,8)+.45,.7,.10);tok(at(10)+.3,240,.06);tok(at(10)+.45,240,.05);bitis(at(11),.07);adim(at(11,1),at(12)-.2,3.4,.05);ugul(at(12),D,.02,300,1200);pop(at(12),.05);pop(at(12,1),.05);ding(at(12,2)+.2,1300,.04);tada(at(13,4)+1.0,.03)
def e_karinca():
    kus(0,D,.016);ek(0,nr(f(g(D),300,1200)),.008);kagit(at(0),.6,.06);tok(at(0,2)+.3,520,.06,14,.5);[tok(at(0,4)+i*.09,1700,.018,90,.05) for i in range(16)];[tok(at(1)+i*.07,1700,.018,90,.05) for i in range(16)];pop(at(1,5)+.2,.07,380);[tok(at(2)+i*.06+r.uniform(0,.03),r.uniform(1300,2000),.02,90,.05) for i in range(60)];pop(at(2,8),.05);kagit(at(3),.7,.07);pop(at(3,4),.06,300);[tok(at(3,5)+i*.08,r.uniform(1800,2600),.02,60,.06) for i in range(8)];[tok(at(3,6)+i*.06,r.uniform(1300,2000),.02,90,.05) for i in range(16)];tok(at(4)+.7,240,.12);[tok(at(4,3)+i*.05,r.uniform(1300,2000),.022,90,.05) for i in range(24)];[su_(at(5)+i*.45,.4,.06) for i in range(4)];pop(at(5,8),.04)
    ding(at(6),700,.03);[tok(at(6,2)+i*.13,900+60*i,.045,40,.12) for i in range(9)];gicir(at(7)+.3,.6,.05,240);[vis(at(7,3)+i*.3,.35,.03,900,3000) for i in range(4)];ek(at(8),nr(f(g(.5),200,900))*np.sin(np.pi*T(.5)/.5),.05);[citir(at(8,2)+i*.25,.09) for i in range(7)];pop(at(8,7),.05);kagit(at(9),.5,.05);vis(at(9,2),2.0,.02,300,1200);tok(at(10),130,.10);[tok(at(11)+i*.045,r.uniform(1200,2000),.03,90,.05) for i in range(28)];gicir(at(11)+.2,.6,.03,200);tada(at(12),.045);pop(at(12,4),.05,500);ding(at(13),440,.03);tok(at(13,4),150,.08);[gicir(at(13,5)+i*.3,.25,.05,300+40*i) for i in range(3)];pop(at(13,5)+1.05,.14,260);bitis(at(13,5)+1.25,.05)
def e_masa():
    sys.path.insert(0,'masa');import akis as A
    ek(0,nr(f(g(D),60,260)),.010);ek(0,nr(f(g(D),2000,6000)),.0012);[tok(i*1.+.35,1900 if i%2 else 1600,.012,90,.05) for i in range(int(D))]
    def bas(t,k=.05,n=9):
        for i in range(n):u=T(.018);ek(t+i*.014,nr(f(g(.018),1400,6500))*np.exp(-u*190),k*r.uniform(.7,1.1))
        u=T(.17);ek(t,nr(f(osc(148,.17)**5+.4*g(.17),180,1500))*np.sin(np.pi*u/.17)**.5,k*.55)
    [bas(B+a-.02) for a,*_ in A.Y if a is not None]
    kagit(.08,.7,.05);kagit(B+2.1,.35,.035);ding(B+2.75,2350,.018,.8);ding(B+2.9,2900,.010,.6);kagit(B+20.55,.3,.035);kagit(B+28.5,.5,.045);tok(B+24.35,240,.05)
    q=B+A.AKT
    while q<D-.12:bas(q,.040+.012*min(1,(q-B-A.AKT)/2),4);q+=.055
    ding(B+25.62,1318,.030,1.6)
    x[:]*=2.3
def e_fon():
    ek(0,nr(f(g(D),70,300)),.008);kagit(.2,.6,.06);[ding(.45+i*.09,1700+90*(i%4),.010,.5) for i in range(7)];tok(at(0,6),420,.05,30,.15)
    ek(at(1)-.2,nr(f(g(at(3)-at(1)+.1),90,900))*np.sin(np.linspace(0,np.pi,int((at(3)-at(1)+.1)*SR)))**.5,.05);kut(at(1,1),.16);[ding(q,r.uniform(1500,2600),.007,.35) for q in np.arange(at(1)-.1,at(3)-.3,.085)]
    kagit(at(3)-.1,.4,.05);gicir(at(3)+.4,.4,.012,260);[tok(q,260,.035,40,.12) for q in np.arange(at(3)+.35,at(4)-.3,.36)];[tok(at(3)+.5+.045*4.9*i+.3,900+30*i,.035,50,.12) for i in range(12)];ding(at(3,8),1200,.02)
    vis(at(4)-.15,.4,.05,400,2200);[tok(at(4)+.15+i*.032+r.uniform(0,.02),r.uniform(1300,2300),.014,80,.06) for i in range(55)];tok(at(4,1),180,.09)
    kus(at(5)-.1,at(6)-.3,.012);ugul(at(5)-.1,at(6)-.1,.014);adim(at(5),at(6)-.2,2.4,.035);gicir(at(5)+.2,.9,.018,240);kut(at(5,6),.12)
    tok(at(6),130,.12);[tok(at(6,1)+.12+i*.045,1000+22*i,.04,45,.12) for i in range(24)];[tok(at(6,8)+i*.09,700+80*i,.04,50,.1) for i in range(4)];ding(at(6,8)+.4,1318,.035,1.5);kut(at(6,8)+.38,.12)
    [tok(at(7)-.1+i*.25,2200 if i%2 else 1800,.035,80,.06) for i in range(int((at(8)-at(7))/.25))];ding(at(7),784,.02,1.8)
    ruzgar(at(8)-.1,at(9)-.2,.02,120,500);gicir(at(8)+.1,.6,.035,210);ek(at(8)+.55,nr(f(osc(np.linspace(320,900,int(.35*SR))+60*np.sin(T(.35)*70),.35),200,3000))*np.exp(-T(.35)*7),.04);kut(at(8,5),.16);tok(at(8,6),150,.08)
    ruzgar(at(9)-.1,D,.022,200,900);[tok(q,150,.05,30,.2) for q in np.arange(at(9)+.1,D-.5,.34)];[tok(q+.09,140,.04,30,.2) for q in np.arange(at(9)+.1,D-.5,.34)];ding(at(9)+.3,466,.022,1.6);ding(at(9)+.3,587,.018,1.6)
def e_kupur():
    v=T(D);ek(0,nr(f(g(D),50,220)),.010);mk=nr(f(osc(46,D)**3+.5*g(D),40,300))*(.45+.55*np.sin(2*np.pi*1.55*v)**2);ek(0,mk,.012)  # uzaktan matbaa
    dm=lambda t,k=.16:(tok(t,92,k,20,.35),ek(t,nr(f(g(.10),300,3200))*np.exp(-T(.10)*60),k*.35),kagit(t+.04,.16,k*.10))
    def gec(t):kagit(t,.75,.055);vis(t,.75,.022,200,1500);[tok(t+.06*i,340,.02,60,.08) for i in range(12)];tok(t+.76,120,.10,24,.3)
    kagit(.1,.35,.04);dm(at(0,4)-.06,.17);dm(at(0,5)-.05,.13);vis(at(1),.5,.03,900,4000);dm(at(1,3)-.05,.12)
    [gec(at(q)-.35) for q in(2,4,5,7,10)]
    dm(at(2)+.30,.09);dm(at(2,3)-.08,.17);[tok(q,r.uniform(900,1300),.018,70,.07) for q in np.arange(at(3)+.05,at(3,7)+.42,.042)];dm(at(3,8)-.05,.12)
    dm(at(4,1)+.30,.17);dm(at(4,7)-.05,.11);[tok(at(4,1)+i*.022,520+r.uniform(-60,60),.016,60,.08) for i in range(94)]
    dm(at(5)+.42,.14);dm(at(5,7)-.05,.10);vis(at(5,9)-.1,.8,.03,150,900);tok(at(5,9)+.68,110,.10);dm(at(5,13)-.05,.16);dm(at(6),.09);[tok(at(6,1)-.1+i*.05,1100+50*i,.02,60,.07) for i in range(13)];dm(at(6,1)+.6,.17);ding(at(6,1)+.62,1175,.022,1.4)
    dm(at(8)-.1,.13);[tok(at(7)+.45+i*.0125,r.uniform(700,1000),.011,80,.05) for i in range(131)];dm(at(8,4)-.08,.16);[tok(at(8,4)+i*.021,r.uniform(420,620),.014,70,.06) for i in range(90)];dm(at(9)-.05,.09);dm(at(9,3)-.05,.16)
    tok(at(10)+.45,300,.07);dm(at(10,1)-.08,.10);dm(at(10,2)-.05,.17);kut(at(11)+.02,.32);kagit(at(11)+.1,.3,.03);[tok(at(12)+i*.06,620,.022,60,.07) for i in range(13)];dm(at(12,1)-.05,.10);dm(at(12,4)-.05,.17);ding(at(12,4)+.05,440,.026,1.8);dm(at(13)-.08,.13)
EF={k[2:]:v for k,v in dict(globals()).items() if k.startswith('e_')}
