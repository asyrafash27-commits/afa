"""Jana index.html dan compositions/*.html. Jalankan: python3 scripts/build.py"""
import json,os,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D=json.load(open(R+"/scripts/cuts.json")); SEG=[s["start"] for s in D["segs"]]
TALK=D["total"]; END=round(TALK+3.2,2)
FONT="".join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url('assets/fonts/{f}') format('woff2');}}\n" for n,w,f in
 [("LG",400,"league-gothic-latin-400-normal.woff2")]+[("Pop",w,f"poppins-latin-{w}-normal.woff2") for w in (500,600,700,800)])
BASE=FONT+""":root{--crimson:#E0305C;--ivory:#FFF4E6;--gold:#F0BC5E;--ink:rgba(16,12,17,.80)}
*{margin:0;padding:0;box-sizing:border-box}
"""
CARD="""#root{position:absolute;inset:0;font-family:'Pop';color:var(--ivory)}
.zone{position:absolute;left:120px;top:288px;width:720px;height:200px;display:flex;align-items:center;justify-content:center}
.card{background:var(--ink);border:1.5px solid rgba(255,244,230,.16);border-radius:26px;box-shadow:0 18px 50px rgba(0,0,0,.45);padding:24px 34px;width:100%}
.k{font-weight:600;font-size:30px;color:var(--gold);line-height:1.2}
.h{font-family:'LG';font-size:92px;line-height:.98;text-transform:uppercase;letter-spacing:.01em}
.ic{fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
"""
IC=dict(users='<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><path d="M16 3.128a4 4 0 0 1 0 7.744"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><circle cx="9" cy="7" r="4"/>',
school='<path d="M14 21v-3a2 2 0 0 0-4 0v3"/><path d="M18 4.933V21"/><path d="m4 6 7.106-3.79a2 2 0 0 1 1.788 0L20 6"/><path d="m6 11-3.52 2.147a1 1 0 0 0-.48.854V19a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-5a1 1 0 0 0-.48-.853L18 11"/><path d="M6 4.933V21"/><circle cx="12" cy="9" r="2"/>',
cap='<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/>',
check='<path d="M20 6 9 17l-5-5"/>')
def ic(n,s,c=""): return f'<svg class="ic {c}" width="{s}" height="{s}" viewBox="0 0 24 24">{IC[n]}</svg>'
hosts=[]; sfx=[]
def scene(id,start,end,css,html,js,sound=(),kind="graphics",z=6,card=True):
    d=round(end-start,3)
    out='' if not card else f'tl.to("#{id}-z",{{opacity:0,y:-18,duration:.22,ease:"power2.in"}},{round(d-.24,3)});'
    open(f"{R}/compositions/{id}.html","w").write(f"""<template>
<style>
{BASE}{CARD if card else ''}{css}
</style>
<div id="root" data-composition-id="{id}" data-width="1080" data-height="1920">
{html}
</div>
<script>
(() => {{
const tl = gsap.timeline({{ paused: true }});
const at = t => +(t - {start}).toFixed(3); // masa filem -> masa babak
{js}
{out}
window.__timelines["{id}"] = tl;
}})();
</script>
</template>
""")
    hosts.append(f'<div id="{id}" data-composition-id="{id}" data-composition-src="compositions/{id}.html" data-start="{start}" data-duration="{d}" data-track-index="{3 if kind=="graphics" else 4}" data-track-kind="{kind}" data-width="1080" data-height="1920" style="z-index:{z}"></div>')
    for s in sound: sfx.append(s)
IN=lambda sel,t,x="":f'tl.fromTo("{sel}",{{opacity:0,y:26,scale:.96}},{{opacity:1,y:0,scale:1,duration:.42,ease:"expo.out"{x}}},{t});'
POP=lambda sel,t:f'tl.fromTo("{sel}",{{opacity:0,scale:.55}},{{opacity:1,scale:1,duration:.38,ease:"back.out(1.5)"}},{t});'
WHO=["whoosh-short","whoosh"]
# 1 HOOK depan
scene("hook",0,4.45,"""#root{position:absolute;inset:0;font-family:'Pop'}
#hook-rel{position:absolute;left:120px;width:720px;top:960px;text-align:center}
#hook-rel span{display:inline-block;background:var(--crimson);color:var(--ivory);font-family:'LG';font-size:190px;line-height:.92;padding:14px 40px 4px;text-transform:uppercase}
#hook-flash{position:absolute;inset:0;background:var(--ivory);opacity:0}""",
'<div id="hook-flash" data-layout-ignore></div><div id="hook-rel"><span id="hook-relt">Relevan?</span></div>',
"""tl.fromTo("#hook-relt",{opacity:0,scale:1.9,rotation:-7},{opacity:1,scale:1,rotation:-3,duration:.2,ease:"power4.in"},at(.62));
tl.to("#hook-flash",{opacity:.32,duration:.03},at(.8)); tl.to("#hook-flash",{opacity:0,duration:.25,ease:"power2.out"},at(.84));
tl.to("#hook-relt",{opacity:0,scale:.8,duration:.16,ease:"power3.in"},at(1.7));""",
[("impact-bass-1",.82,.55),("whoosh-short",.62,.3)],card=False)
# 2 nama
scene("nama",4.75,6.6,""".nm{display:flex;align-items:center;gap:24px;width:auto}#nama-bar{width:8px;height:96px;background:var(--crimson);border-radius:4px}
.n1{font-weight:700;font-size:46px;line-height:1.15;white-space:nowrap}""",
'<div class="zone" id="nama-z"><div class="card nm" id="nama-c"><div id="nama-bar"></div><div><div class="n1" id="nama-1">Cikgu Osman</div><div class="k" id="nama-2">@cikguosman.hashim</div></div></div></div>',
IN("#nama-c",0)+'tl.fromTo("#nama-bar",{scaleY:0},{scaleY:1,duration:.4,ease:"expo.out"},.1);tl.fromTo("#nama-2",{opacity:0},{opacity:1,duration:.25},.28);',[("whoosh-short",4.75,.22)])
# 3 masih relevan
scene("relevan",6.62,8.75,"""#relevan-c{display:flex;align-items:center;gap:28px;width:auto;padding:18px 38px 18px 26px}#relevan-b{width:108px;height:108px;border-radius:50%;background:var(--crimson);display:grid;place-items:center;flex:none}
#relevan-b path{stroke-width:3;stroke-dasharray:30;stroke-dashoffset:30}""",
f'<div class="zone" id="relevan-z"><div class="card" id="relevan-c"><div id="relevan-b">{ic("check",66)}</div><div><div class="k">PPD</div><div class="h">Masih relevan</div></div></div></div>',
IN("#relevan-c",0)+POP("#relevan-b","at(6.88)")+'tl.to("#relevan-b path",{strokeDashoffset:0,duration:.3,ease:"power2.out"},at(7.0));',[("pop",6.95,.5)])
# 4 rapat dengan masyarakat
nodes=[(80,46),(80,154),(210,22),(210,178),(510,22),(510,178),(640,46),(640,154)]
scene("rapat",9.05,12.4,"""#rapat-svg{position:absolute;inset:0}#rapat-svg line{stroke:var(--gold);stroke-width:3;opacity:.75}
.nd{position:absolute;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%;background:var(--ivory);color:#1a1218;display:grid;place-items:center}
#rapat-p{position:absolute;left:260px;top:35px;width:200px;height:130px;border-radius:24px;background:var(--crimson);display:grid;place-items:center;font-family:'LG';font-size:112px;line-height:1;padding-top:8px}""",
'<div class="zone" id="rapat-z"><svg id="rapat-svg" viewBox="0 0 720 200" width="720" height="200">'+"".join(f'<line id="rapat-l{i}" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" x1="360" y1="100" x2="{x}" y2="{y}"/>' for i,(x,y) in enumerate(nodes))+'</svg>'+"".join(f'<div class="nd" id="rapat-n{i}" style="left:{x}px;top:{y}px">{ic("users",36)}</div>' for i,(x,y) in enumerate(nodes))+'<div id="rapat-p">PPD</div></div>',
POP("#rapat-p","at(9.1)")+"".join(f'tl.to("#rapat-l{i}",{{strokeDashoffset:0,duration:.35,ease:"power2.out"}},at({10.0+i*.13:.2f}));'+POP(f"#rapat-n{i}",f"at({10.18+i*.13:.2f})") for i in range(8))
+"".join(f'tl.to(["#rapat-n{i}"],{{x:{(360-x)*.13:.0f},y:{(100-y)*.1:.0f},duration:.5,ease:"power2.inOut"}},at(11.2));' for i,(x,y) in enumerate(nodes)),[("pop",9.12,.35),("click-soft",10.18,.4),("click-soft",10.44,.35),("click-soft",10.7,.4),("click-soft",10.96,.35)])
# 5 kredibiliti + keberkesanan
scene("naik",15.9,20.95,""".row{display:flex;align-items:center;gap:22px}.row+.row{margin-top:14px}.lb{font-weight:700;font-size:33px;width:290px}.tr{flex:1;height:22px;border-radius:11px;background:rgba(255,244,230,.16);overflow:hidden}.fl{height:100%;border-radius:11px;background:linear-gradient(90deg,var(--crimson),var(--gold));transform-origin:left}#naik-k{margin-bottom:12px}""",
'<div class="zone" id="naik-z"><div class="card" id="naik-c"><div class="k" id="naik-k">Tingkatkan lagi</div><div class="row" id="naik-1"><div class="lb">Kredibiliti</div><div class="tr"><div class="fl" id="naik-f1"></div></div></div><div class="row" id="naik-2"><div class="lb">Keberkesanan</div><div class="tr"><div class="fl" id="naik-f2"></div></div></div></div></div>',
IN("#naik-c",0)+"".join(f'tl.fromTo("#naik-{i}",{{opacity:.25}},{{opacity:1,duration:.2}},at({t}));tl.fromTo("#naik-f{i}",{{scaleX:.12}},{{scaleX:1,duration:.95,ease:"power3.out"}},at({t}));' for i,t in((1,17.2),(2,18.8))),[("whoosh",15.9,.2),("sparkle",18.9,.16)])
# 6 ruang penambahbaikan
scene("ruang",21.3,24.35,"""#ruang-c{text-align:center;position:relative;background:none;border:none;box-shadow:none;width:auto;padding:22px 54px}.co{position:absolute;width:44px;height:44px;border:0 solid var(--gold)}
#ruang-a{left:0;top:0;border-width:6px 0 0 6px}#ruang-b{right:0;top:0;border-width:6px 6px 0 0}#ruang-d{left:0;bottom:0;border-width:0 0 6px 6px}#ruang-e{right:0;bottom:0;border-width:0 6px 6px 0}#ruang-c .h{text-shadow:0 4px 24px rgba(0,0,0,.6);font-size:88px}#ruang-c .k{text-shadow:0 2px 12px rgba(0,0,0,.8)}""",
'<div class="zone" id="ruang-z"><div class="card" id="ruang-c"><i class="co" id="ruang-a"></i><i class="co" id="ruang-b"></i><i class="co" id="ruang-d"></i><i class="co" id="ruang-e"></i><div class="k" id="ruang-k">Ruang masih ada untuk</div><div class="h" id="ruang-h">Penambahbaikan</div></div></div>',
"".join(f'tl.fromTo("#ruang-{c}",{{x:{x},y:{y},opacity:0}},{{x:0,y:0,opacity:1,duration:.7,ease:"expo.out"}},0);' for c,x,y in(("a",230,60),("b",-230,60),("d",230,-60),("e",-230,-60)))+'tl.fromTo("#ruang-k",{opacity:0},{opacity:1,duration:.3},.25);tl.fromTo("#ruang-h",{opacity:0,filter:"blur(8px)"},{opacity:1,filter:"blur(0px)",duration:.25},at(22.0));',[("whoosh",21.3,.25)])
# 7 guru, ibu bapa, sekolah
CH=[("guru","cap","Guru",28.5),("ibu","users","Ibu bapa",29.15),("sek","school","Sekolah",30.18)]
scene("bantu",27.15,32.55,"""#bantu-z{flex-direction:column;gap:14px}#bantu-k{font-size:34px;text-shadow:0 2px 14px rgba(0,0,0,.85)}.chs{display:flex;gap:18px;width:100%}.ch{flex:1;background:var(--ink);border:1.5px solid rgba(255,244,230,.16);border-radius:24px;height:142px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;font-weight:700;font-size:34px;line-height:1.1}.ch svg{color:var(--gold)}""",
'<div class="zone" id="bantu-z"><div class="k" id="bantu-k">PPD membantu</div><div class="chs">'+"".join(f'<div class="ch" id="bantu-{i}">{ic(n,56)}<span>{t}</span></div>' for i,n,t,_ in CH)+'</div></div>',
'tl.fromTo("#bantu-k",{opacity:0,filter:"blur(6px)"},{opacity:1,filter:"blur(0px)",duration:.25},at(27.45));'+"".join(POP(f"#bantu-{i}",f"at({t})") for i,_,_,t in CH),[("pop",t+.04,v) for (_,_,_,t),v in zip(CH,(.5,.42,.5))])
# 8 keupayaan pegawai & staf
scene("upaya",35.4,41.2,""".st{display:flex;align-items:flex-end;gap:14px;height:148px}.sb{width:44px;border-radius:10px 10px 0 0;background:linear-gradient(0deg,var(--crimson),var(--gold));transform-origin:bottom}#upaya-c{display:flex;align-items:center;gap:36px;padding:20px 32px}.tg{display:flex;gap:12px;margin-top:8px}.tg span{font-weight:600;font-size:29px;border:2px solid var(--gold);border-radius:30px;padding:3px 18px;white-space:nowrap}""",
'<div class="zone" id="upaya-z"><div class="card" id="upaya-c"><div class="st">'+"".join(f'<div class="sb" id="upaya-s{i}" style="height:{h}px"></div>' for i,h in enumerate((44,78,112,148)))+'</div><div><div class="k">Tingkatkan</div><div class="h" style="font-size:84px">Keupayaan</div><div class="tg"><span id="upaya-p">Pegawai</span><span id="upaya-q">Staf</span></div></div></div></div>',
IN("#upaya-c",0)+"".join(f'tl.fromTo("#upaya-s{i}",{{scaleY:0}},{{scaleY:1,duration:.5,ease:"expo.out"}},at({36.65+i*.18:.2f}));' for i in range(4))+POP("#upaya-p","at(37.95)")+POP("#upaya-q","at(39.4)"),[("whoosh-short",35.4,.22),("click-soft",37.99,.45),("click-soft",39.44,.45)])
# 9 relevan / tidak relevan
scene("tanya",46.9,49.95,"""#tanya-z{gap:20px}.tt{flex:1;height:150px;border-radius:26px;display:grid;place-items:center;font-family:'LG';font-size:80px;line-height:1;text-transform:uppercase;text-align:center;background:var(--ink);border:3px solid rgba(255,244,230,.2);padding-top:8px;white-space:nowrap}#tanya-b{flex:1.45}.on{position:absolute;inset:-3px;border-radius:26px;border:5px solid var(--gold);opacity:0}.tt{position:relative}""",
'<div class="zone" id="tanya-z"><div class="tt" id="tanya-a">Relevan<i class="on" id="tanya-ao"></i></div><div class="tt" id="tanya-b">Tidak relevan<i class="on" id="tanya-bo"></i></div></div>',
POP("#tanya-a","at(47.1)")+POP("#tanya-b","at(48.05)")+"".join(f'tl.set("#tanya-{c}",{{opacity:{o}}},at({t}));' for c,o,t in(("ao",1,47.3),("ao",0,48.2),("bo",1,48.2),("bo",0,48.85),("ao",1,48.85),("ao",0,49.15),("bo",1,49.15),("bo",0,49.45),("ao",1,49.45))),[("pop",47.14,.42),("pop",48.09,.36)])
# 10 singkatan
scene("ppd",50.1,52.3,"""#ppd-c{width:auto;padding:20px 40px}#ppd-c div{font-weight:700;font-size:44px;line-height:1.24;white-space:nowrap}#ppd-c b{color:var(--gold);font-weight:800}""",
'<div class="zone" id="ppd-z"><div class="card" id="ppd-c"><div id="ppd-1"><b>P</b>ejabat</div><div id="ppd-2"><b>P</b>endidikan</div><div id="ppd-3"><b>D</b>aerah</div></div></div>',
IN("#ppd-c",0)+"".join(f'tl.fromTo("#ppd-{i}",{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.28,ease:"power4.out"}},at({t}));' for i,t in((1,50.26),(2,50.6),(3,50.94))),[("click-soft",50.3,.4),("click-soft",50.64,.36),("click-soft",50.98,.4)])
# 11 penting / signifikan
scene("penting",56.9,60.3,"""#penting-z{flex-direction:column}#penting-k{font-size:36px;text-shadow:0 2px 14px rgba(0,0,0,.85)}#penting-w{position:relative;width:720px;height:150px}.pw{position:absolute;inset:0;text-align:center;font-family:'LG';font-size:158px;line-height:1;text-transform:uppercase;text-shadow:0 6px 30px rgba(0,0,0,.55)}#penting-2{color:var(--gold)}""",
'<div class="zone" id="penting-z"><div class="k" id="penting-k">Peranan yang lebih</div><div id="penting-w"><div class="pw" id="penting-1">Penting</div><div class="pw" id="penting-2" data-layout-allow-overlap>Signifikan</div></div></div>',
'tl.fromTo("#penting-k",{opacity:0,filter:"blur(6px)"},{opacity:1,filter:"blur(0px)",duration:.25},at(57.0));tl.fromTo("#penting-1",{opacity:0,y:70},{opacity:1,y:0,duration:.35,ease:"power4.out"},at(57.68));tl.to("#penting-1",{opacity:0,y:-70,duration:.2,ease:"power3.in"},at(58.82));tl.fromTo("#penting-2",{opacity:0,y:70},{opacity:1,y:0,duration:.35,ease:"power4.out"},at(59.0));',[("whoosh-short",57.68,.3),("whoosh",59.0,.3)])
# 12 senarai semak
LI=[("Penambahbaikan",61.1),("Pengupayaan",62.85),("Komprehensif",65.5)]
scene("cara",60.65,66.7,"""#cara-c{padding:18px 36px;width:560px}.li{display:flex;align-items:center;gap:20px;font-weight:700;font-size:39px;line-height:1.36}.bx{width:38px;height:38px;border-radius:10px;background:var(--crimson);display:grid;place-items:center}""",
'<div class="zone" id="cara-z"><div class="card" id="cara-c">'+"".join(f'<div class="li" id="cara-{i}"><span class="bx" id="cara-b{i}">{ic("check",28)}</span>{t}</div>' for i,(t,_) in enumerate(LI))+'</div></div>',
IN("#cara-c",0)+"".join(f'tl.fromTo("#cara-{i}",{{opacity:.0,x:-20}},{{opacity:1,x:0,duration:.3,ease:"power4.out"}},at({t}));'+POP(f"#cara-b{i}",f"at({t+.1:.2f})") for i,(_,t) in enumerate(LI)),[("whoosh-short",60.65,.2)]+[("pop",t+.14,.4) for _,t in LI])
# 13 kad penutup
scene("tamat",round(TALK-.35,2),END,"""#root{position:absolute;inset:0;font-family:'Pop';color:var(--ivory)}#tamat-bg{position:absolute;inset:0;background:var(--crimson)}#tamat-bg2{position:absolute;inset:0;background:radial-gradient(90% 60% at 47% 40%,#3a1523 0%,#150c12 70%)}
#tamat-t{position:absolute;left:110px;width:730px;top:520px;text-align:center}#tamat-1{font-family:'LG';font-size:330px;line-height:.9}#tamat-2{font-family:'LG';font-size:138px;line-height:1;text-transform:uppercase;color:var(--gold)}#tamat-3{font-weight:600;font-size:37px;line-height:1.4;margin-top:34px}#tamat-4{font-weight:500;font-size:31px;margin-top:40px;color:rgba(255,244,230,.78)}""",
'<div id="tamat-bg"></div><div id="tamat-bg2"></div><div id="tamat-t"><div id="tamat-1">PPD</div><div id="tamat-2">Masih relevan</div><div id="tamat-3">dengan penambahbaikan<br>dan pengupayaan</div><div id="tamat-4">@cikguosman.hashim</div></div>',
"""tl.fromTo("#tamat-bg",{yPercent:100},{yPercent:0,duration:.35,ease:"power3.inOut"},0);tl.fromTo("#tamat-bg2",{yPercent:100},{yPercent:0,duration:.4,ease:"power3.inOut"},.14);
tl.fromTo("#tamat-1",{opacity:0,scale:1.35},{opacity:1,scale:1,duration:.4,ease:"expo.out"},.5);tl.fromTo("#tamat-2",{opacity:0,filter:"blur(10px)"},{opacity:1,filter:"blur(0px)",duration:.25},.78);
tl.fromTo("#tamat-3",{opacity:0},{opacity:1,duration:.3},1.05);tl.fromTo("#tamat-4",{opacity:0},{opacity:1,duration:.3},1.3);""",[("whoosh-cinematic",round(TALK-.35,2),.3),("impact-bass-2",round(TALK+.17,2),.5)],card=False,z=9)
# KAPSYEN
W=[dict(t=w["t"],s=w["s"],e=w["e"]) for w in json.load(open(R+"/scripts/words.json"))]
FIX={"berlega":"berlegar","teranan":"peranan","BPD":"PPD","perupayaan":"pengupayaan","menjabat.":"mencabar.","bagaimanakah":"bagaimana","Kita":"Kita"}
m=[]
for w in W:
    w["t"]=FIX.get(w["t"],w["t"])
    if w["t"].startswith("-"): m[-1]["t"]+=w["t"]; m[-1]["e"]=w["e"]
    else: m.append(w)
for i,w in enumerate(m):            # noktah akhir ayat ikut transkrip pertama
    if i+1<len(m) and m[i+1]["t"] in("Kita","Jadi") and w["t"][-1] not in ".,": w["t"]+="."
m=[w for w in m if w["s"]>=1.4]
LINES="""Ini persoalan yang timbul|dan berlegar sekarang ini.|Pada pandangan saya,|PPD masih relevan|dan ia sesuatu organisasi|yang sangat rapat|dengan masyarakat.|Seharusnya kita memikirkan|bagaimana untuk meningkatkan lagi|kredibiliti|dan keberkesanan PPD itu.|Jadi, ruang untuk|penambahbaikan masih ada,|di mana kita boleh|menambah baik fungsi-fungsi PPD|untuk membantu para guru,|ibu bapa|dan sekolah-sekolah yang ada|di sekitar PPD.|Kita juga harus melihat|bagaimana kita boleh|meningkatkan lagi keupayaan|pegawai-pegawai di PPD,|staf-staf di PPD|agar PPD ini memainkan|peranan dan fungsi|yang lebih baik lagi.|Jadi, jika timbul persoalan|tentang relevan|atau tidak relevan|yang PPD ini|atau Pejabat Pendidikan Daerah ini,|maka kita harus melihat|ke masa hadapan|di mana PPD ini|memainkan peranan|yang lebih penting lagi,|yang lebih signifikan lagi|tetapi dengan penambahbaikan,|dengan pengupayaan|yang lebih tinggi lagi|dan komprehensif|untuk menghadapi masa hadapan|yang lebih mencabar.""".replace("menambah baik","menambah~baik").split("|")
g=[];k=0; nz=lambda t:re.sub(r"[^a-z]","",t.lower())
for l in LINES:
    c=[]
    for t in l.split(" "):
        w=m[k]; k+=1; assert nz(t)==nz(w["t"]),(t,w["t"]); w["t"]=t.replace("~"," "); c.append(w)
    g.append(c)
assert k==len(m),(k,len(m))
hh="";jj=""
for i,c in enumerate(g):
    s=max(c[0]["s"]-.04,1.88 if i==0 else 0); e=c[-1]["e"]+.12
    if i+1<len(g): nx=round(g[i+1][0]["s"]-.04,3); e=nx if nx-e<.4 else e
    else: e=min(e,TALK-.2)
    hh+=f'<div class="g" id="cap-{i}">'+" ".join(f'<span id="cap-{i}-{j}">{w["t"]}</span>' for j,w in enumerate(c))+'</div>\n'
    jj+=f'tl.set("#cap-{i}",{{visibility:"visible"}},{s:.3f});tl.fromTo("#cap-{i}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.12,ease:"power2.out"}},{s:.3f});'
    for j,w in enumerate(c):
        jj+=f'tl.set("#cap-{i}-{j}",{{color:"#F0BC5E"}},{w["s"]:.3f});'
        if j+1<len(c): jj+=f'tl.set("#cap-{i}-{j}",{{color:"#FFF4E6"}},{c[j+1]["s"]:.3f});'
    jj+=f'tl.set("#cap-{i}",{{opacity:0,visibility:"hidden"}},{e:.3f});\n'
scene("captions",0,TALK,"""#root{position:absolute;inset:0;font-family:'Pop'}.g{position:absolute;left:150px;width:650px;bottom:690px;text-wrap:balance;text-align:center;font-weight:700;font-size:54px;line-height:1.22;color:var(--ivory);visibility:hidden;text-shadow:0 2px 6px rgba(0,0,0,.9),0 0 26px rgba(0,0,0,.75)}""",hh,jj,kind="captions",z=8,card=False)
# KAMERA: potongan jump cut disorok dengan tukar saiz syot
Z=[(0,1.16),(1,1.0),(2,1.12),(3,1.0),(4,1.14),(6,1.0),(8,1.16),(10,1.0),(12,1.13),(14,1.0),(15,1.15),(16,1.02),(17,1.15),(18,1.04)]
cam="".join(f'tl.set("#cam",{{scale:{z}}},{SEG[i]});' for i,z in Z if i)
cam+='tl.to("#cam",{scale:1.1,duration:.16,ease:"power4.out"},.8);tl.set("#cam",{scale:1.0},%s);'%SEG[1]
cam+='tl.to("#cam",{scale:1.14,duration:.5,ease:"power2.inOut"},6.6);tl.to("#cam",{scale:1.02,duration:.7,ease:"power2.inOut"},9.6);tl.to("#cam",{scale:1.13,duration:.5,ease:"power2.inOut"},42.2);tl.to("#cam",{scale:1.14,duration:.6,ease:"power2.inOut"},58.6);tl.to("#cam",{scale:1.2,duration:2.6,ease:"power1.in"},66.8);'
cam=re.sub(r'tl\.set\("#cam",\{scale:1\.12\},4\.\d+\);','tl.set("#cam",{scale:1.06},%s);'%SEG[2],cam)
ON={"impact-bass-1":0,"impact-bass-2":0}; DUR={}
import subprocess
au=""; lanes=[]
for i,(n,t,v) in enumerate(sorted(sfx,key=lambda s:s[1])):
    d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{R}/assets/sfx/{n}.mp3"])); off=SFXOFF.get(n,0) if (SFXOFF:=json.load(open(R+"/scripts/sfx_onset.json"))) else 0
    lead=min(off,t,.4) if n.startswith("whoosh") else 0; ms=0 if n.startswith("whoosh") else max(off-.01,0)
    st=round(t-lead,3) if n.startswith("whoosh") else round(t,3); ms+= (off-lead) if n.startswith("whoosh") else 0
    du=round(min(d-ms,END-st,2.6),3); ln=next((k for k,x in enumerate(lanes) if x<=st),len(lanes)); lanes[ln:ln+1]=[st+du]
    au+=f'<audio id="sfx-{i}" src="assets/sfx/{n}.mp3" data-start="{st}" data-duration="{du}" data-media-start="{ms:.3f}" data-volume="{v}" data-track-index="{11+ln}"></audio>\n'
GR=json.dumps(json.load(open(R+"/scripts/grade.json")))
B1=(0,1.9333); B2=(SEG[15],SEG[16]+1.6)
def v(id,src,s,d,z,idx,extra=""): return f'<video id="{id}" class="clip" src="{src}" data-start="{s}" data-duration="{round(d,4)}" data-track-index="{idx}" muted playsinline {extra} data-color-grading=\'{GR}\' style="z-index:{z}"></video>'
open(R+"/index.html","w").write(f"""<!doctype html>
<html lang="ms">
<head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><title>Adakah PPD masih relevan?</title>
<script src="assets/gsap.min.js"></script>
<style>
{BASE}html,body{{width:1080px;height:1920px;overflow:hidden;background:#0c090c}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden}}
#cam{{position:absolute;inset:0;transform-origin:480px 520px}}
#cam video{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}
.behind{{position:absolute;left:0;width:960px;text-align:center;font-family:'LG';text-transform:uppercase;color:var(--ivory);z-index:2;line-height:1;white-space:nowrap}}
#b-ppd{{top:150px;font-size:640px}}
#b-depan{{top:300px;font-size:244px;color:var(--gold)}}
#scrim{{position:absolute;inset:0;z-index:4;background:linear-gradient(180deg,rgba(8,5,9,.25) 0,rgba(8,5,9,0) 620px,rgba(8,5,9,0) 1000px,rgba(8,5,9,.26) 1180px,rgba(8,5,9,.5) 1920px)}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div id="cam">
{v("talk","assets/talk.mp4",0,TALK,1,0)}
<div class="behind clip" id="b-ppd" data-start="0" data-duration="{B1[1]}" data-track-index="1"><span id="b-ppd-t" style="display:inline-block">PPD</span></div>
<div class="behind clip" id="b-depan" data-start="52.5" data-duration="{round(B2[1]-52.5,3)}" data-track-index="1"><span id="b-depan-t" style="display:inline-block">Ke hadapan</span></div>
{v("cut-hook","assets/cut-hook.webm",0,B1[1],3,2,"data-layout-allow-occlusion")}
{v("cut-depan","assets/cut-depan.webm",B2[0],B2[1]-B2[0],3,2,"data-layout-allow-occlusion")}
</div>
<div id="scrim"></div>
{chr(10).join(hosts)}
<audio id="voice" src="assets/voice.wav" data-start="0" data-duration="{TALK}" data-volume="1" data-track-index="10"></audio>
{au}</div>
<script>
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#b-ppd-t",{{scale:1.12}},{{scale:1,duration:.5,ease:"expo.out"}},0);
tl.to("#b-ppd-t",{{opacity:0,y:-60,duration:.2,ease:"power3.in"}},1.7);
tl.fromTo("#b-depan-t",{{opacity:0,x:-260}},{{opacity:1,x:0,duration:.6,ease:"expo.out"}},53.7);
tl.to("#b-depan-t",{{opacity:0,x:260,duration:.28,ease:"power3.in"}},{round(B2[1]-.32,3)});
{cam}
window.__timelines["main"] = tl;
</script>
</body>
</html>
""")
print("ok",END,"groups",len(g),"windows",B1,B2,"lanes",len(lanes)); print(" | ".join(" ".join(w["t"] for w in c) for c in g))
