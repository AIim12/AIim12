import html,math,random,os
W=880; O='assets/'; os.makedirs(O,exist_ok=True)
F="font-family=\"'Segoe UI',Inter,Ubuntu,Helvetica,Arial,sans-serif\""; M="font-family=\"Consolas,'DejaVu Sans Mono',Menlo,monospace\""
CY,GR,AM,PK,TX,MU,LN="#22d3ee","#34d399","#fbbf24","#fb7185","#eaf6fb","#93a9bb","#21384d"
def t(x,y,s,z=15,c=TX,w=400,a="start",f=F,e=""): return f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" font-weight="{w}" text-anchor="{a}" {f} {e}>{html.escape(s)}</text>'
CSS='''@keyframes tw{0%,100%{opacity:.1}50%{opacity:.4}}@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(-7px)}}
.tw{animation:tw 3s ease-in-out infinite}.fl{animation:fl 5s ease-in-out infinite}@media (prefers-reduced-motion:reduce){*{animation:none!important}}'''
def save(n,h,b,label,css="",frame=True,a=CY,z=GR):
    bg=f'<rect x="2" y="2" width="{W-4}" height="{h-4}" rx="18" fill="url(#bg)"/>' if frame else ''
    bd=f'<rect x="2" y="2" width="{W-4}" height="{h-4}" rx="18" fill="none" stroke="url(#ed)" stroke-opacity=".45" stroke-width="1.5"/>' if frame else ''
    open(O+n+'.svg','w',encoding='utf8').write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="{html.escape(label)}"><style>{CSS}{css}</style><defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#071320"/><stop offset=".6" stop-color="#0a1f30"/><stop offset="1" stop-color="#0b2a33"/></linearGradient>
<linearGradient id="ed" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0" spreadMethod="reflect"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{z}"/></linearGradient>
<linearGradient id="nm" gradientUnits="userSpaceOnUse" x1="40" y1="0" x2="470" y2="0" spreadMethod="reflect"><stop offset="0" stop-color="{CY}"/><stop offset="1" stop-color="{GR}"/></linearGradient>
<radialGradient id="o1"><stop offset="0" stop-color="{a}" stop-opacity=".16"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient><radialGradient id="o2"><stop offset="0" stop-color="{z}" stop-opacity=".12"/><stop offset="1" stop-color="{z}" stop-opacity="0"/></radialGradient>
<filter id="gw" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="9"/></filter><clipPath id="cl"><rect x="3" y="3" width="{W-6}" height="{h-6}" rx="17"/></clipPath></defs>{bg}<g clip-path="url(#cl)">{b}</g>{bd}</svg>''')
def stars(h,n,seed):
    random.seed(seed); r=''; k=0
    while k<n:
        x,y=random.randint(15,W-15),random.randint(12,h-12); dl,rr,c=random.random()*3,random.choice([1,1.3,1.8]),random.choice([CY,GR,TX,AM])
        if (h==290 and x<520 and 30<y<262) or (h==390 and ((x<505 and 28<y<300) or y>300)) or (h==260 and (y<85 or y>172)): 
            if random.random()<.97: continue
            y=16
        k+=1; r+=f'<circle class="tw" style="animation-delay:-{dl:.1f}s" cx="{x}" cy="{y}" r="{rr}" fill="{c}"/>'
    return r
# banner
N=[(600,92),(676,58),(752,96),(826,64),(820,168),(734,186),(650,164),(588,214),(690,238),(786,244)]
E=[(0,1),(1,2),(2,3),(3,4),(2,5),(4,5),(5,6),(6,0),(6,7),(7,8),(8,5),(8,9),(9,4),(1,6)]
P=[7,6,1,2,4]; d='M'+' L'.join(f'{N[i][0]} {N[i][1]}' for i in P)
b=f'<circle class="gl" cx="700" cy="140" r="230" fill="url(#o1)"/><circle class="gl" style="animation-delay:-2s" cx="330" cy="270" r="200" fill="url(#o2)"/>'+stars(290,16,3)
b+=''.join(f'<line x1="{N[i][0]}" y1="{N[i][1]}" x2="{N[j][0]}" y2="{N[j][1]}" stroke="#35566d" stroke-width="1.6"/>' for i,j in E)
b+=f'<path d="{d}" fill="none" stroke="{AM}" stroke-width="3" stroke-linejoin="round" opacity=".85"/>'
b+=''.join(f'<circle cx="{x}" cy="{y}" r="{10 if i in P else 6}" fill="{"#0a1f30" if i not in P else (AM if i==4 else CY)}" stroke="{CY if i in P else MU}" stroke-width="2"/>' for i,(x,y) in enumerate(N))
b+=f'<circle r="6" fill="#dfeef5"><animateMotion dur="4s" repeatCount="indefinite" path="{d}"/></circle>'
b+=t(46,46,"from people import ideas",13,MU,f=M,e='class="fl" opacity=".7"')+t(560,272,"git push origin main",13,MU,f=M,e='class="fl" style="animation-delay:-2s" opacity=".7"')
b+=t(44,138,"Izzettin Aslan",60,"url(#nm)",800)
b+=t(46,178,"Software Engineering Student",22,TX,600)+t(46,210,"> full-stack web apps with Python and React",15.5,CY,f=M)+t(46,246,"İstanbul  ·  Arabic  ·  Turkish  ·  English",15,MU)
save('banner',290,b,"Izzettin Aslan, Software Engineering Student")
# typing
PH=["Software Engineering Student in İstanbul","Python  ·  FastAPI  ·  React","Turning ideas into working apps","Arabic  ·  Turkish  ·  English"]
cyc=4*len(PH); b='';css=''
for i,s in enumerate(PH):
    w=len(s)*13; x=(W-w)/2; a0=i*100/len(PH); q=100/len(PH)
    css+=f'.c{i}{{animation:k{i} {cyc}s linear infinite}}.v{i}{{animation:s{i} {cyc}s step-end infinite}}'
    fr=lambda p:f'{a0+q*p:.2f}%'
    typ=''.join(f'{a0+q*.4*k/len(s):.2f}%{{transform:translateX({13*k}px)}}' for k in range(len(s)+1))
    css=css.replace(f'.c{i}{{animation:k{i} {cyc}s linear infinite}}',f'.c{i}{{animation:k{i} {cyc}s step-end infinite}}')
    css+=f'@keyframes k{i}{{0%{{transform:translateX(0)}}{typ}{fr(.9999)}{{transform:translateX(0)}}}}@keyframes s{i}{{0%{{opacity:{1 if i==0 else 0}}}{fr(0) if i else "0.01%"}{{opacity:1}}{fr(.96)}{{opacity:0}}100%{{opacity:0}}}}'
    b+=f'<clipPath id="p{i}"><rect class="c{i}" x="{x-w-2}" y="0" width="{w+2}" height="60"/></clipPath><g class="v{i}" {"" if i==0 else "opacity=\'0\'"}><g clip-path="url(#p{i})"><text x="{x}" y="39" font-size="23" font-weight="600" fill="{CY}" {M} textLength="{w}" xml:space="preserve">{html.escape(s)}</text></g><rect class="c{i}" x="{x+2}" y="18" width="3" height="27" fill="{AM}"/></g>'
save('typing',60,b,"; ".join(PH),css,False)
save('divider',14,f'<rect x="0" y="6" width="{W}" height="2" fill="{LN}"/><rect y="5" width="240" height="4" rx="2" fill="url(#nm)"><animate attributeName="x" values="-240;{W}" dur="5s" repeatCount="indefinite"/></rect>',"",frame=False)
def steps(y,S,col):
    xs=[90+i*(700/(len(S)-1)) for i in range(len(S))]
    r=f'<line x1="{xs[0]}" y1="{y}" x2="{xs[-1]}" y2="{y}" stroke="{LN}" stroke-width="3"/><line x1="{xs[0]}" y1="{y}" x2="{xs[-1]}" y2="{y}" stroke="{col}" stroke-width="3" stroke-dasharray="700"><animate attributeName="stroke-dashoffset" values="700;0;0" keyTimes="0;.75;1" dur="6s" repeatCount="indefinite"/></line>'
    for i,(x,s) in enumerate(zip(xs,S)): r+=f'<circle cx="{x}" cy="{y}" r="8" fill="#0a1f30" stroke="{col}" stroke-width="3"/>'+t(x,y+30,s,14.5,TX,600,"middle")
    return r+f'<circle cy="{y}" r="6" fill="#fff"><animate attributeName="cx" values="{xs[0]};{xs[-1]};{xs[-1]}" keyTimes="0;.75;1" dur="6s" repeatCount="indefinite"/></circle>'
def card(n,title,tag,sub,pts,right,S,a,z,fn,css=""):
    tw=len(tag)*7.6+26; x0=40+len(title)*18.5+(36 if "IMDb" in title else 22)
    b=f'<circle class="gl" cx="700" cy="110" r="220" fill="url(#o1)"/><circle class="gl" style="animation-delay:-2s" cx="120" cy="360" r="200" fill="url(#o2)"/>'+stars(390,7,len(title))
    b+=t(40,62,title,33,TX,800)+f'<rect x="{x0}" y="38" width="{tw}" height="27" rx="13.5" fill="{a}" fill-opacity=".18" stroke="{a}"/>'+t(x0+tw/2,56,tag,13,a,700,"middle")+t(40,92,sub,16,MU)
    for i,p in enumerate(pts): b+=f'<path d="M42 {123+i*33} l5 5 l9 -11" fill="none" stroke="{a}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'+t(68,129+i*33,p,16)
    b+=f'<rect x="512" y="34" width="334" height="254" rx="14" fill="#050e18" stroke="{LN}"/><circle cx="532" cy="54" r="4.5" fill="{PK}"/><circle cx="548" cy="54" r="4.5" fill="{AM}"/><circle cx="564" cy="54" r="4.5" fill="{GR}"/>'+t(582,59,fn,13,MU,f=M)+right+steps(326,S,a)
    save(n,390,b,f"{title}: {sub}",css,True,a,z)
# InternConnect
C=2*math.pi*42
r=t(532,96,"Frontend Dev",19,TX,700)+t(532,118,"Istanbul · remote",13.5,MU)+f'<circle cx="784" cy="128" r="42" fill="none" stroke="{LN}" stroke-width="9"/><circle cx="784" cy="128" r="42" fill="none" stroke="{GR}" stroke-width="9" stroke-linecap="round" transform="rotate(-90 784 128)" stroke-dasharray="{C*.86:.0f} 400"><animate attributeName="stroke-dasharray" values="0 400;{C*.86:.0f} 400;{C*.86:.0f} 400" keyTimes="0;.3;1" dur="6s" repeatCount="indefinite"/></circle>'+t(784,135,"86%",20,TX,800,"middle")+t(784,194,"match",13,MU,a="middle")
x,y=532,136
for s,ok in [("JavaScript",1),("FastAPI",1),("TypeScript",1),("Tailwind",1),("English",0)]:
    w=len(s)*7.8+24
    if x+w>728: x,y=532,y+34
    c=GR if ok else AM; r+=f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="13" fill="{c}" fill-opacity=".16" stroke="{c}" stroke-opacity=".6"/>'+t(x+w/2,y+18,s,13,c,600,"middle"); x+=w+8
r+=t(532,262,"To learn next:",14,MU)+t(630,262,"fluent English",14,AM,700)
card('internconnect','InternConnect','TEAM OF 2','Matches students with internships by skill',["Match score and missing skills","Student, employer and admin views","Two-factor login and password reset","Skill paths from a graph database","53 backend tests passing"],r,["Add skills","See matches","Apply","Get hired"],CY,GR,"matches.live")
# ReorderAI
r=t(532,92,"Coffee beans",17,TX,700)+t(532,112,"stock left, by day",13,MU)+f'<g><rect class="gl" style="animation-duration:2s" x="738" y="76" width="92" height="27" rx="13.5" fill="{PK}"/>'+t(784,94,"HIGH RISK",12.5,"#fff",800,"middle")+'</g>'
for i,h in enumerate([104,82,58,33,12,0,0]):
    bx=540+i*42; c=[GR,GR,AM,AM,PK,PK,PK][i]
    if h: r+=f'<rect x="{bx}" y="{238-h}" width="27" height="{h}" rx="4" fill="{c}"><animate attributeName="height" values="0;{h};{h}" keyTimes="0;{.1+.05*i:.2f};1" dur="6s" repeatCount="indefinite"/><animate attributeName="y" values="238;{238-h};{238-h}" keyTimes="0;{.1+.05*i:.2f};1" dur="6s" repeatCount="indefinite"/></rect>'
    r+=t(bx+13.5,258,str(i+1),12.5,MU,a="middle")
r+=f'<line x1="532" y1="238.5" x2="830" y2="238.5" stroke="{LN}" stroke-width="2"/><line x1="805.5" y1="146" x2="805.5" y2="238" stroke="{CY}" stroke-width="2" stroke-dasharray="5 5"/>'+t(830,138,"delivery: day 7",13,CY,700,"end")+t(532,278,"Example data",11.5,MU)
card('reorderai','ReorderAI','TEAM PROJECT','Warns a business before it runs out of stock',["My part: original idea and concept","My part: backend, testing, bug fixing","AI agents watch weather and prices","Forecasts sales for the next 7 days","A person approves every order"],r,["Watch","Forecast","Draft order","You approve"],AM,PK,"stock.live")
# IMDb
D=[123,157,151,106,141,127,67,44,31,20,15,5,5,3,3,0,1,1]
r=t(532,92,"Ratings of the IMDb Top 1000",15.5,TX,700)
for i,v in enumerate(D):
    h=v*.86; bx=538+i*16.4; k=.06+.02*i
    if v: r+=f'<rect x="{bx:.1f}" y="{248-h:.1f}" width="12" height="{h:.1f}" rx="2.5" fill="{AM if v==157 else GR}"><animate attributeName="height" values="0;{h:.1f};{h:.1f}" keyTimes="0;{k:.2f};1" dur="7s" repeatCount="indefinite"/><animate attributeName="y" values="248;{248-h:.1f};{248-h:.1f}" keyTimes="0;{k:.2f};1" dur="7s" repeatCount="indefinite"/></rect>'
r+=f'<line x1="532" y1="248.5" x2="834" y2="248.5" stroke="{LN}" stroke-width="2"/>'+t(538,270,"7.6",12.5,MU)+t(834,270,"9.3",12.5,MU,a="end")+t(834,128,"most common: 7.7",13,AM,700,"end")
card('imdb','IMDb Dashboard','FULL STACK','Explores 1,000 top-rated films',["Filter by year, votes and genre","Ratings, decades and votes in charts","Finds great films with few votes","Python API with caching","React and Material UI interface"],r,["Load data","Filter","Analyse","Chart"],GR,CY,"dashboard.live")
SCORE=[('Category',40),('Colour',20),('Place',20),('Date',20)]
# Lost-and-Found: the app's own scoring (category, colour, place, date)
def item(x,lab,name,place,c): return f'<rect x="{x}" y="76" width="142" height="62" rx="10" fill="{c}" fill-opacity=".1" stroke="{c}" stroke-opacity=".7"/>'+t(x+12,95,lab,11.5,c,700)+t(x+12,113,name,13.5,TX,600)+t(x+12,130,place,12,MU)
r=item(532,"LOST","My black wallet","Library",PK)+item(686,"FOUND","Black wallet","Library",CY)
for i,(n,p) in enumerate(SCORE):
    y=164+i*24; k=.1+.07*i
    r+=t(532,y,n,13.5,MU)+f'<rect x="606" y="{y-10}" width="160" height="9" rx="4.5" fill="{LN}"/><rect x="606" y="{y-10}" width="{160*p/40:.0f}" height="9" rx="4.5" fill="{CY}"><animate attributeName="width" values="0;{160*p/40:.0f};{160*p/40:.0f}" keyTimes="0;{k:.2f};1" dur="7s" repeatCount="indefinite"/></rect>'+t(830,y,f"+{p}",13.5,TX,700,"end")
r+=t(532,272,"Match score",14,MU)+t(830,273,f"{sum(p for _,p in SCORE)} / 100",18,GR,800,"end")
card('lostfound','Lost-and-Found','TEAM OF 8','Matches lost and found items on campus',["My part: backend development","My part: user testing","Scores every match out of 100","6-digit code to collect the item","Alerts when an item is found"],r,["Report","Match","Claim","Collect"],CY,AM,"match.live")
# Crypto
random.seed(11); v=60;Q=[]
for _ in range(30): v+=random.uniform(-7,10.2); Q.append(v)
lo,hi=min(Q),max(Q); pt=[(540+i*10,226-(p-lo)/(hi-lo)*112) for i,p in enumerate(Q)]; n=len(pt)
mx=sum(a for a,_ in pt)/n; my=sum(c for _,c in pt)/n; sl=sum((a-mx)*(c-my) for a,c in pt)/sum((a-mx)**2 for a,_ in pt)
r=t(532,92,"Price trend",15.5,TX,700)+t(830,92,"example data",12,MU,a="end")+f'<line x1="532" y1="238.5" x2="834" y2="238.5" stroke="{LN}" stroke-width="2"/><line x1="540" y1="{my+sl*(540-mx):.1f}" x2="830" y2="{my+sl*(830-mx):.1f}" stroke="{MU}" stroke-width="1.5" stroke-dasharray="5 5"/><polyline points="'+" ".join(f"{a},{c:.1f}" for a,c in pt)+f'" fill="none" stroke="{PK}" stroke-width="2.5" stroke-linejoin="round" pathLength="100" stroke-dasharray="100"><animate attributeName="stroke-dashoffset" values="100;0;0" keyTimes="0;.5;1" dur="7s" repeatCount="indefinite"/></polyline>'+t(532,268,"Trend:",14,MU)+t(580,268,"Uptrend",14,GR,700)+t(830,268,"linear regression",12.5,MU,a="end")
card('crypto','Crypto Analytics','TEAM PROJECT','Tracks coin prices from the command line',["Live prices from the CoinGecko API","Price history saved in MongoDB","Trend, volatility and momentum","Retries when the price API fails","Automated tests with pytest"],r,["Fetch","Save","Analyse","Report"],PK,AM,"trend.live")
# journey
J=[("Crypto Analytics","Dec 2025",PK),("IMDb Dashboard","Jan 2026",GR),("InternConnect","May 2026",CY),("ReorderAI","Oct 2026",AM),("Lost-and-Found","Dec 2026",GR)]
xy=[(100+i*170,126+(34 if i%2 else -34)) for i in range(5)]; d=f'M{xy[0][0]} {xy[0][1]}'
for (x1,y1),(x2,y2) in zip(xy,xy[1:]): d+=f' C{x1+85} {y1} {x2-85} {y2} {x2} {y2}'
b=f'<circle class="gl" cx="440" cy="130" r="260" fill="url(#o1)"/>'+stars(260,12,8)+f'<path d="{d}" fill="none" stroke="#35566d" stroke-width="3" stroke-dasharray="3 9" stroke-linecap="round"/><path d="{d}" fill="none" stroke="url(#nm)" stroke-width="4" stroke-linecap="round" pathLength="100" stroke-dasharray="100"><animate attributeName="stroke-dashoffset" values="100;0;0" keyTimes="0;.75;1" dur="8s" repeatCount="indefinite"/></path>'
for i,((x,y),(n,dt,c)) in enumerate(zip(xy,J)):
    up=i%2==0; b+=f'<circle class="gl" cx="{x}" cy="{y}" r="19" fill="{c}" fill-opacity=".15"/><circle cx="{x}" cy="{y}" r="9" fill="{c}"/>'+t(x,y-46 if up else y+42,n,15.5,TX,700,"middle")+t(x,y-28 if up else y+60,dt,13,MU,a="middle")
b+=f'<circle r="7" fill="#dfeef5"><animateMotion dur="8s" repeatCount="indefinite" path="{d}" keyPoints="0;1;1" keyTimes="0;.75;1" calcMode="linear"/></circle>'
save('journey',260,b,"My projects over time: "+", ".join(f"{n} ({x})" for n,x,_ in J))
def wv(y,a): return f'M-880 {y} '+' '.join(f'q110 {-a} 220 0 t220 0' for _ in range(4))+f' V120 H-880 Z'
save('footer',110,f'<path d="{wv(58,34)}" fill="{CY}" opacity=".35"><animateTransform attributeName="transform" type="translate" from="0" to="440" dur="9s" repeatCount="indefinite"/></path><path d="{wv(72,26)}" fill="{GR}" opacity=".45"><animateTransform attributeName="transform" type="translate" from="440" to="0" dur="12s" repeatCount="indefinite"/></path>',"",frame=False)
