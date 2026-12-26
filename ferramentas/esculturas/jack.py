# Jack Geisel (forma humana, F6) no corpo padrão do jogo: mesma altura e mesma largura do modelo antigo (o esqueleto dele já era o do herói).
# Desenho: ferramentas/urso-trovao/referencias/folha_4_vistas.jpg. python3 jack.py -> modelos/chefe_jack.json
import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
from heroi import *
U = globals().get('FERA')   # fera.py reaproveita este arquivo (roupa, cristais, runas) e troca cabeça, pelagem e proporções
C = c = Hum('fera' if U else 'jack', 'homem'); H = Heroi(c); pel = H.img('Corpo', .8)
mat('pele', 0, 0x6e5a64, None, img=pel, tom=0xd9bfb2, var=.06, rug=.15); mat('pata', 0, 0x14151c, 0x8a90a0, .5, .9, 9, 'pelo', img=pel, tom=0x545761, var=.12); mat('pe', 0, 0x14203c, 0x8a9ac0, .4, .8, 9, img=pel, tom=0x5a6276, var=.15, mancha=(0x2a64c8, .8, 7))
mat('pelo', 0xe4e6f2, 0x8088b0, 0xffffff, .5, .8, 9, 'pelo', var=.12); mat('cab', 0xe2e4f0, 0x747a9e, 0xffffff, .5, 1, 12, 'pelo', var=.14); mat('capuz', 0x766c50, 0x2a261c, 0xb4a880, .4, .7, 8, 'pano'); mat('calca', 0x5a5f6c, 0x1c1e28, 0x8c94a4, .3, .8, 9, 'pano', var=.15)
mat('tiras', 0x4a4650, 0x18161c, 0x8a8490, .6, .7, 9, 'pano'); mat('faixa', 0x9a8c60, 0x3a3222, 0xd8c894, .5, .8, 9, 'pano'); mat('pano1', 0xa8946c, 0x44382a, 0xe0ceA0, .4, .8, 8, 'pano'); mat('pano2', 0x7c7f8c, 0x2c2e3a, 0xb0b4c4, .4, .8, 8, 'pano'); mat('couro', 0x7e4c3c, 0x281410, 0xc89078, .7, .6, 9); mat('bronze', 0xb08a48, 0x38260e, 0xffe0a0, 1, .4, 9, 'martelado', met=.4)
mat('cris', 0x1f56c4, 0x0a1a58, 0x7cc4ff, 1, .35, 7, 'martelado', met=.35, var=.35); mat('cris2', 0x2f8af0, 0x1038a0, 0xc8f0ff, 1, .3, 7, 'martelado', met=.35, var=.3); mat('garra', 0x23242c, 0x08080c, 0x8a90a8, 1, .3); mat('pedra', 0x23262f, 0x0a0b10, 0x5c6474, .9, .5); mat('runa', 0x58c0ff, brilho=1); mat('tatu', 0x3c5a68, 0x223440, None, rug=.1, var=.1); mat('cica', 0xb07468, 0x6a4048, None, rug=.1); mat('preto', 0x24201e, 0x0a0808, 0x5a5048, .6, .5); mat('branco', 0xe8eef4, 0x8a98b0, None, rug=.05, var=0)
u, l, h, hd, yc = c.UA, c.LA, c.HA, c.HD, c.UC.y
# corpo do herói: tronco, braços, rosto e mãos (os dedos meio fechados, em garra)
gar = H.dedos((14, 34, 30), (6, 16, 18), 7)
def torso(p, n, w):   # mais seco e fibroso, como o modelo antigo
    q = gar(p, n, w); k = sm(l.x+.05, h.x-.02, abs(p.x))*(p.y > 1.3); return q+n*(.006*k)
rd = random.Random(4); den = lambda p: .016*math.sin(p.y*90+p.z*70)+.012*math.sin(p.z*150)
def pm(p, d): x = abs(p.x)+den(p)*1.6; return ('pata' if x > (l.x-.02 if U else l.x+.115) and p.y > 1.2 else 'pelo' if U and (p.y > 1.2 and x > u.x+.075 or p.z < -.005+den(p)*.6) else 'pele')
corpo = H.malha('Corpo', pm, lambda p, d: 'Leg' not in d and 'Foot' not in d and 'Toe' not in d and p.y > c.HI.y+.02 and not (U and p.y > 1.565), True, torso, .55)
H.alvo(corpo)
pes = H.malha('Corpo', 'pe', lambda p, d: ('Foot' in d or 'Toe' in d or 'ball' in d or 'LowerLeg' in d) and p.y < .19, True, lambda p, n, w: p+n*.004, .5)
# calça: as próprias pernas do corpo, folgadas
def folga(p, n, w): k = sm(.10, .55, p.y); return p+n*(.012+.012*k+.004*math.sin(p.y*60+p.x*40))
H.malha('Corpo', 'calca', lambda p, d: .115 < p.y < 1.0 and abs(p.x) < .25 and 'Hand' not in d, True, folga, .5)
def cabeca():
    global wr
    H.malha('Eyes', 'branco', red=.3); H.malha('Eyebrows', 'cab', move=lambda p, n, w: p+V((0, .001, .003))+n*.003, red=.35)
    for sg, m_ in ((1, 'runa'),): c.poe(esfera('iris', (sg*.0325, 1.6995, .0795), .0085, m_, (1, 1, .45)), 'Head')
    # tapa-olho no olho direito, com a tira em volta da cabeça
    eixo = lambda p: V((0, 1.71, 0)); H.alvo(corpo)
    o = prisma('tapa', [(-.020, .013), (.019, .015), (.022, 0), (.008, -.020), (-.008, -.021), (-.021, -.004)], .008, 'preto', None, .003, curva=lambda x, y, z: (-.034+x, 1.699+y, .094+z-abs(x+.004)*.45-max(0, -x)*.4)); c.poe(o, 'Head')
    def tira(a0, a1, y0, y1, n=22):
        P = []
        for i in range(n+1): a = math.radians(a0+(a1-a0)*i/n); y = y0+(y1-y0)*i/n; q, no = H.cola(V((math.sin(a)*.3, y, math.cos(a)*.3)), V((0, y, 0))); q and P.append((*(q+V((math.sin(a), 0, math.cos(a)))*.004), .0065))
        c.poe(tubo('tira', P, 'preto', 5, ach=.45), 'Head')
    tira(-15, 110, 1.712, 1.765); tira(-26, -110, 1.700, 1.70)
    # cabelo comprido para trás (cabelo e barba do jogo, em branco) + mechas, rabo e tranças
    H.malha('Hair_Long', 'cab', lambda p, d: p.z < .035 or p.y > 1.775, red=.6); H.malha('Hair_Beard', 'cab', move=lambda p, n, w: p+n*.004, red=.6)
    c.fc = c.HD+V((0, .105, .012)); P = []
    for i in range(44):   # mechas penteadas para trás
        a = rd.uniform(-2.1, 2.1)+PI; e = rd.uniform(.1, 1.25); r = .108; p = V((math.sin(a)*math.sin(e)*r, 1.735+math.cos(e)*r*.92, math.cos(a)*math.sin(e)*r*1.12-.012)); P.append((p, (p.x*3, -.25-.9*(e > .8), -1.2)))
    c.poe(pelos('mec', P, 'cab', .12, .018, seed=8, jit=.25, n=3), 'Head')
    wr = lambda p: {'Head': sm(1.44, 1.64, p.y), 'UpperChest': 1-sm(1.44, 1.64, p.y)}
    for i, (x, r) in enumerate(((0, .040), (.030, .030), (-.030, .030), (.055, .022), (-.055, .022))): c.poe(tubo('rab', [(x*.4, 1.775, -.105, r*.7), (x, 1.72, -.150, r), (x*1.3, 1.62, -.165, r*1.05), (x*1.5, 1.52, -.175, r*.8), (x*1.7, 1.43-.02*(i % 2), -.180, .003)], 'cab', 7, 12, .7), wr)
    c.poe(torno('elr', [(.030, -.012), (.036, -.006), (.036, .006), (.030, .012)], 'couro', 12, (0, 1.765, -.128), (1, .8), eixo=(0, .7, -.7)), 'Head')
    for sg in (1, -1):
        c.poe(tubo('tr', [(sg*.080, 1.765, .030, .010), (sg*.096, 1.70, -.002, .013), (sg*.098, 1.62, .022, .013), (sg*.090, 1.55, .055, .012), (sg*.086, 1.49, .080, .006)], 'cab', 6, 18, aneis=.2), wr)
    # barba cheia que termina em duas pontas amarradas
    c.barba('cab', .17, .078, .92, seed=6, n=36, big=False); f = c.fc
    for sg in (1, -1):
        c.poe(tubo('bg', [(sg*.005, f.y-.037, f.z+.094, .010), (sg*.030, f.y-.045, f.z+.088, .013), (sg*.054, f.y-.075, f.z+.070, .010), (sg*.060, f.y-.125, f.z+.070, .002)], 'cab', 6, 9), 'Head')
        c.poe(tubo('pt', [(sg*.026, f.y-.17, f.z+.080, .030), (sg*.030, f.y-.235, f.z+.085, .024), (sg*.032, f.y-.262, f.z+.086, .014), (sg*.034, f.y-.30, f.z+.088, .020), (sg*.034, f.y-.35, f.z+.086, .002)], 'cab', 8, 14, aneis=.07), wr); c.poe(torno('am', [(.017, -.014), (.021, -.008), (.021, .008), (.017, .014)], 'couro', 10, (sg*.032, f.y-.262, f.z+.086)), 'UpperChest')
if not U: cabeca()
# cicatriz no peito e tatuagens em grega nos braços e nas costelas
cen = lambda p: V((p.x*.25, p.y, -.02)); H.alvo(corpo); H.risco([(.15, 1.40, .3), (.06, 1.29, .3), (-.02, 1.22, .3), (-.13, 1.10, .3)], .009, 'cica', cen, afina=1); H.risco([(.02, 1.27, .3), (.045, 1.235, .3)], .006, 'cica', cen, afina=1)
br = lambda x, a: V((x, u.y+math.sin(math.radians(a))*.2, u.z+math.cos(math.radians(a))*.2)); ebr = lambda p: V((p.x, u.y, u.z))
def grega(L, larg=.016): U or H.risco([br(x, a) for x, a in L], larg, 'tatu', ebr, par=True, passo=.014)
for a0 in (-10, 62, 134): grega([(.262, a0), (.262, a0+58), (.330, a0+58), (.330, a0+14), (.292, a0+14), (.292, a0+38)])
grega([(.352, a) for a in range(-60, 200, 20)]); grega([(.372, a) for a in range(-60, 200, 20)], .006)
for a0 in (0, 90): grega([(.395, a0), (.440, a0), (.440, a0+50), (.410, a0+50), (.410, a0+24)], .010)
for i in range(3): H.risco([(.42, 1.235-.045*i, .10), (.36, 1.225-.045*i, .22), (.27, 1.245-.045*i, .30)], .011, 'tatu', cen, par=True, afina=.7)
for sg in (1, -1): H.risco([(sg*.04, 1.44, -.4), (sg*.10, 1.40, -.4), (sg*.10, 1.33, -.4), (sg*.05, 1.33, -.4)], .012, 'tatu', cen)
# antebraço: pelo branco que escurece, cristais e garras
P = []
for i in range(0 if U else 48): a = rd.uniform(0, 2*PI); x = rd.uniform(l.x+.03, l.x+.17); r = .050-.10*(x-l.x-.03); P.append(((x, l.y+math.sin(a)*r, l.z+math.cos(a)*r), (1.4, math.sin(a)*.45, math.cos(a)*.45)))
P and c.par(pelos('pa', P, 'pelo', .060, .013, seed=3, jit=.4, n=3), ['LeftLowerArm', 'LeftHand'][:1][0])
P = [((x := rd.uniform(l.x+.14, h.x-.0), l.y+math.sin(a := rd.uniform(0, 2*PI))*.040, l.z+math.cos(a)*.040), (1.4, math.sin(a)*.4, math.cos(a)*.4)) for i in range(0 if U else 26)]; P and c.par(pelos('pb', P, 'pata', .050, .011, seed=5, jit=.4, n=3), 'LeftLowerArm')
def cristal(p, d, comp, r, m, w, curva=0, par=True, n=5):
    p, d = V(p), V(d).normalized(); k = V((0, curva, 0)); o = tubo('cr', [(*(p-d*r*.6), r*.8), (*(p+d*comp*.18), r), (*(p+d*comp*.55+k*.35), r*.72), (*(p+d*comp+k), .001)], m, n, None, .62)
    for g in o.data.polygons: g.use_smooth = False
    (c.par if par else c.poe)(o, w)
for x, a, k, r in ((.10, 200, .17, .026), (.12, 160, .13, .021), (.145, 235, .12, .019), (.15, 185, .10, .017)): a = math.radians(a); d = V((-.75, math.sin(a)*.2+.55, math.cos(a)*.9)); cristal((l.x+x, l.y+.020, l.z+math.cos(a)*.034), d, k, r, 'cris2', 'LeftLowerArm')
for dn, k in (('Index', .050), ('Middle', .054), ('Ring', .050), ('Little', .042), ('Thumb', .044)):
    p, d = H.ponta('Left', dn); c.par(tubo('ga', [(*(p-d*.020), .0105), (*(p-d*.002), .0098), (*(p+d*k*.55+V((-.004, -.006, 0))), .006), (*(p+d*k+V((-.012, -.016, 0))), .0008)], 'garra', 6, 8), 'LeftHand')
# ombros: pele branca, manto de pelo nas costas, capuz caído e os cristais grandes
def wm(p): d = c.wcapa(p); return d
c.manto('pelo', 1.0, 70 if U else 95, .135, .030, seed=9, larg=.27, y=-.005, frente=False, corte=.35); c.manto('pelo', .92, 45, .12, .026, seed=12, larg=.24, y=.03, frente=False, corte=.1); P = []
for i in range(90 if U else 120): v = rd.random()**.8; a = rd.uniform(-1, 1); L_ = .21*(1-.55*v); P.append(((a*L_, 1.50-.46*v, -.125-.055*(1-a*a)-.02*v), (a*.35, -1.5, -.30)))
c.poe(pelos('cos', P, 'pelo', .21, .042, seed=14, jit=.3, n=3), lambda p: {'UpperChest': sm(1.05, 1.35, p.y), 'Chest': .5*(1-sm(1.05, 1.35, p.y)), 'Spine': .5*(1-sm(1.0, 1.3, p.y))})
P1 = [(0, 1.590, -.125), (.070, 1.590, -.105), (.118, 1.572, -.035), (.118, 1.525, .050), (.098, 1.440, .118), (.078, 1.330, .158)]; W1 = [.115, .125, .125, .115, .085, .030]; WG = lambda p: {'UpperChest': .78, 'LeftShoulder': .22} if p.x > .05 else {'UpperChest': 1}
def lapela(k, e, dob, f0):   # pano do capuz caído: dobra grossa em volta do pescoço que desce em ponta no peito
    T = suave([(*p, w) for p, w in zip(P1, W1)], 25)
    def f(a, b):
        x, y, z, w = T[min(24, round(a*24))]; o = V((x, 0, z+.02)); o = o.normalized() if o.length > .01 else V((0, 0, -1)); t = b*b*.35+b*.65; q = V((x, y, z))-o*.020*k+o*(w*k*t)+V((0, .030*math.sin(PI*min(1, b*1.25))-w*.62*k*t+e, 0)); q += (o+V((0, .6, 0)))*(dob*math.sin(b*13+a*5+f0)*(.4+.6*math.sin(PI*b))); return q
    return f
c.par(pano('gola', lapela(1.0, 0, .006, 0), 24, 9, 'capuz', .014), WG); c.par(pano('gola2', lapela(.62, .018, .004, 2), 24, 6, 'capuz', .014), WG)
c.poe(carne('cpz', [((.05, 1.545, -.150), .062, (-.05, 1.545, -.150), .062, (1.2, .9, .8)), ((.03, 1.49, -.185), .060, (-.03, 1.49, -.185), .060, (1.2, 1, .7)), ((0, 1.44, -.195), .040, (0, 1.38, -.195), .012)], 'capuz', .012, 3, 700, .006), 'UpperChest')
def chifre(P, m, w, n=6):
    if U: P = [(.13+(x-.13)*.80, 1.50+(y-1.50)*.80-abs(z+.09)*.1, z-max(0, y-1.50)*.75-.02, r*.95) for x, y, z, r in P]
    k = P[0][3], max(p[3] for p in P); Q_ = suave([p[:3] for p in P], 11); o = tubo('ch', [(*q, (k[0]+(k[1]-k[0])*min(1, i/3))*(1-max(0, (i-2)/8)**1.6)+.0008) for i, q in enumerate(Q_)], m, n, None, .55, torce=.04)
    for g in o.data.polygons: g.use_smooth = False
    c.par(o, w)
ws = (lambda p: {'UpperChest': .9, 'LeftShoulder': .1}) if U else (lambda p: {'UpperChest': .55, 'LeftShoulder': .45})   # no urso (curvado) os cristais ficam presos nas costas e inclinados para trás
chifre([(.13, 1.51, -.085, .050), (.25, 1.550, -.100, .056), (.352, 1.655, -.105, .052), (.418, 1.79, -.100, .036), (.445, 1.945, -.085, .002)], 'cris', ws); chifre([(.14, 1.535, -.07, .018), (.195, 1.60, -.075, .021), (.205, 1.69, -.08, .001)], 'cris2', ws); chifre([(.15, 1.42, -.12, .024), (.27, 1.385, -.145, .031), (.38, 1.395, -.150, .024), (.475, 1.43, -.140, .001)], 'cris', ws); chifre([(.12, 1.46, -.14, .016), (.19, 1.50, -.20, .018), (.23, 1.56, -.245, .001)], 'cris2', ws)
# pingentes de pedra com runa nas pontas do capuz
for sg, R_ in ((1, [[(-.012, .022), (-.012, -.026)], [(-.012, .022), (.012, .008)], [(.012, .008), (.012, -.026)], [(-.012, -.002), (.012, -.012)]]), (-1, [[(-.008, .024), (-.008, -.026)], [(-.008, .010), (.014, -.004)], [(.014, -.004), (.010, -.026)]])):
    M = TM((sg*.088, 1.268, .166), x=8); wp = {'UpperChest': .5, 'Chest': .5}; W_ = lambda p: wp
    for k in range(3): c.poe(poe(torno('elo', [(.0095, -.0035), (.0125, 0), (.0095, .0035)], 'garra', 8, eixo=((1, 0, 0) if k % 2 else (0, 0, 1))), TM((sg*.082, 1.342-.014*k, .160))), W_)
    c.poe(prisma('pin', [(-.018, .044), (.018, .044), (.030, .012), (.020, -.050), (0, -.062), (-.020, -.050), (-.030, .012)], .020, 'pedra', M, .004), W_)
    for a, b in R_: c.poe(poe(tubo('ru', [(a[0], a[1]-.004, .0115, .0030), (b[0], b[1]-.004, .0115, .0030)], 'runa', 4), M), W_)
# cintura: faixas, cinto torto com ponta solta, saiote cruzado e tiras com discos de bronze
y = c.HI.y; k = .93
for i, (yy, m_, r, hh, inc) in enumerate(((y+.140, 'pano1', .166, .060, .018), (y+.108, 'pano2', .170, .060, -.022), (y+.060, 'pano1', .176, .060, .014), (y+.020, 'pano2', .180, .060, -.012))):
    o = c.loft([(yy-hh/2, r*k, r*.80*k, 0, -.012), (yy-hh*.2, (r+.010)*k, (r*.80+.010)*k, 0, -.012), (yy+hh*.25, (r+.008)*k, (r*.80+.008)*k, 0, -.012), (yy+hh/2, r*k*.97, r*.78*k, 0, -.012)], m_, 26, esp=.010, rel=lambda a, y_, i=i: .004*math.sin(a*7+i*2+y_*50), M=Matrix.Rotation(inc*3, 4, 'Z') if False else None)
    for v in o.data.vertices: q = a_(v.co); v.co = b_(V((q.x, q.y+q.x*inc*6, q.z)))
    c.v(o, lambda p: c.wb(p, .2))
for inc, yy, r in ((-.16, y+.070, .187), (.10, y+.046, .190)):
    c.poe(tubo('cin', [(math.sin(a)*r*k, yy+math.sin(a)*r*inc*1.6, math.cos(a)*(r*.84)*k-.010, .019) for a in [2*PI*i/28 for i in range(29)]], 'couro', 6, None, 1, ref=(0, 1, 0)) if False else c.loft([(yy-.020, r*k, r*.84*k, 0, -.010), (yy-.016, (r+.007)*k, (r*.84+.007)*k, 0, -.010), (yy+.016, (r+.007)*k, (r*.84+.007)*k, 0, -.010), (yy+.020, r*k, r*.84*k, 0, -.010)], 'couro', 26, esp=.008), lambda p: c.wb(p, .2)); o = c.P[-1][0]
    for v in o.data.vertices: q = a_(v.co); v.co = b_(V((q.x, q.y+q.x*inc*1.3, q.z)))
M = TM((-.040, y+.056, .160), z=-8); c.poe(poe(tubo('fv', [(-.026, .024, 0, .006), (.026, .024, 0, .006), (.026, -.024, 0, .006), (-.026, -.024, 0, .006), (-.026, .024, 0, .006)], 'bronze', 5), M), 'Hips'); c.poe(poe(tubo('fp', [(-.024, 0, .004, .005), (.024, 0, .006, .004)], 'bronze', 5), M), 'Hips')
ws_ = lambda p: c.wb(p, .25)
c.poe(prisma('pta', [(-.016, 0), (.016, 0), (.016, -.13), (0, -.15), (-.016, -.13)], .010, 'couro', TM((-.085, y+.045, .162), z=-14, x=-4), .003), ws_); c.poe(poe(torno('arg', [(.013, -.005), (.019, 0), (.013, .005)], 'bronze', 12, eixo=(0, 0, 1)), TM((-.122, y-.105, .163))), ws_)
def sai(u_, v_):   # saiote cruzado, mais comprido de um lado
    a = -2.75+5.5*u_; co = .14+.20*sm(.25, .95, u_)-.05*sm(.0, .25, .25-u_); r = .186+.055*v_; return (math.sin(a)*r*.98+0, y+.030-co*v_, math.cos(a)*r*.86-.010+.010*math.sin(a*6)*v_)
c.poe(pano('sai', sai, 22, 5, 'pano2', .010, .06, 3), ws_)
def fita(x, comp, z=.178, larg=.030, disco=0, aro=0, m_='tiras'):
    e = .18+.9*x; ws_ = {'Hips': .64, 'LeftUpperLeg': e, 'RightUpperLeg': .36-e}; ws_ = (lambda d: lambda p: d)(ws_)   # cada tira balança inteira (não estica entre as pernas)
    z -= abs(x)*.42; c.poe(pano('ft', lambda a, b: (x+(a-.5)*larg, y+.02-comp*b, z+.028*b+.004*math.sin(b*9+x*30)), 2, 8, m_, .007), ws_); q = V((x, y+.02-comp, z+.030))
    if disco: c.poe(torno('dc', [(0, .006), (disco*.55, .007), (disco*.8, .004), (disco, .006), (disco, -.004), (0, -.005)], 'bronze', 14, q+V((0, -disco*.6, .006)), eixo=(0, .1, 1)), ws_)
    if aro: c.poe(torno('ar', [(aro*.55, -.006), (aro*.78, -.009), (aro, 0), (aro*.78, .009), (aro*.55, .006), (aro*.55, -.006)], 'bronze', 16, q+V((0, -aro*.7, .006)), eixo=(0, .1, 1)), ws_)
for x, L_, d, a, w_ in ((0, .43, 0, .032, .040), (-.052, .32, 0, .026, .032), (.054, .34, 0, .025, .032), (-.090, .26, .020, 0, .026), (.092, .24, .021, 0, .026), (-.030, .18, .022, 0, .022), (.036, .23, .024, 0, .022)): fita(x, L_, disco=d, aro=a, larg=w_)
# faixas cruzadas na perna (coladas na calça)
cal = next(o for o, _ in c.P if o.name.startswith('Corpo') and 'calca' in [m.name for m in o.data.materials]); H.alvo(cal)
def perna(pts, larg=.022, m_='faixa'):
    def ex(p): t = c.UL.lerp(c.LL, max(0, min(1, (c.UL.y-p.y)/(c.UL.y-c.LL.y)))) if p.y > c.LL.y else c.LL.lerp(c.FO, (c.LL.y-p.y)/(c.LL.y-c.FO.y)); return V((t.x+.012, p.y, t.z))
    P = []
    for a, yy in pts: a = math.radians(a); e = ex(V((0, yy, 0))); g = yy > .55; P.append(e+V((math.sin(a)*(.16 if g and math.sin(a) > 0 else .098), 0, math.cos(a)*(.17 if g else .11))))
    H.risco(P, larg, m_, ex, folga=.012, par=True, passo=.022)
perna([(95-9*i, .90-.016*i) for i in range(22)]); perna([(-60+8*i, .82-.014*i) for i in range(20)])
for k0, s0 in ((0, 1), (180, -1), (90, 1), (-60, -1)): perna([(k0+s0*17*i, .47-.0125*i) for i in range(27)], .020)
for yy in (.485, .455, .135, .160): perna([(18*i, yy+.006*math.sin(i)) for i in range(21)], .026)
P = [((c.FO.x+.010+math.sin(a)*.045, rd.uniform(.12, .17), c.FO.z+.0+math.cos(a)*.050), (math.sin(a)*.4, -1.3, math.cos(a)*.4)) for a in [rd.uniform(0, 2*PI) for _ in range(22)]]; c.par(pelos('pp', P, 'pelo', .070, .014, seed=2, n=3), 'LeftLowerLeg')
# pés de fera com garras
for i in range(4): x = c.TO.x-.034+.026*i; c.par(tubo('gp', [(x, .022, c.TO.z+.055-.007*abs(i-1), .014), (x, .026, c.TO.z+.080-.007*abs(i-1), .012), (x+.002, .016, c.TO.z+.110-.007*abs(i-1), .007), (x+.003, .003, c.TO.z+.130-.008*abs(i-1), .001)], 'garra', 6, 8), 'LeftToes')
c.par(torno('tn', [(0, .010), (.018, .009), (.024, .002), (.022, -.006)], 'faixa', 10, (c.FO.x+.02, .105, c.FO.z+.055), eixo=(.2, .7, .7)), 'LeftFoot')
# cauda curta (o modelo antigo já tinha)
c.poe(tubo('cau', [(0, y+.02, -.120, .026), (0, y-.05, -.190, .028), (.01, y-.15, -.270, .026), (.02, y-.25, -.365, .022), (.03, y-.32, -.470, .024), (.03, y-.35, -.560, .004)], 'calca', 7, 16), lambda p: {'Hips': 1}); c.poe(tubo('cap', [(.028, y-.315, -.455, .027), (.03, y-.335, -.515, .030), (.03, y-.36, -.590, .002)], 'cris', 6, 5), 'Hips')
if __name__ == '__main__' and not U: C.fecha()
