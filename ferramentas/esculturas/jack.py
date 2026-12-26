# Jack Geisel (forma humana, F6) no corpo padrão do jogo: mesma altura e mesma largura do modelo antigo (o esqueleto dele já era o do herói).
# Desenho: ferramentas/urso-trovao/referencias/folha_4_vistas.jpg. python3 jack.py -> modelos/chefe_jack.json
import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
from heroi import *
U = globals().get('FERA')   # fera.py reaproveita este arquivo (roupa, cristais, runas) e troca cabeça, pelagem e proporções
C = c = Hum('fera' if U else 'jack', 'homem'); H = Heroi(c); pel = H.img('Corpo', 1.55)
mat('pele', 0, 0x74484c, None, img=pel, tom=0xd8ab98, var=.07, rug=.12, pinta=1); mat('pata', 0, 0x0c0e18, 0x8c9cc0, .5, .8, 9, 'pelo', img=pel, tom=0x4a4e60, var=.15, pinta=1); mat('pe', 0, 0x14203c, 0x8a9ac0, .4, .8, 9, img=pel, tom=0x5a6276, var=.15, mancha=(0x2a4c94, .45, 7), pinta=1)
mat('pelo', 0xdfe6f6, 0x5c6ca0, 0xffffff, tipo='mecha', var=.22); mat('cab', 0xdce2f2, 0x5e6896, 0xffffff, tipo='mecha', var=.28); mat('pelb', 0xc4cce2, 0x5c6ca0, None, .6, .9, 10, 'pelo'); mat('cab0', 0xaab2cc, 0x485078, None, .6, 1, 12, 'pelo'); mat('escura', 0x3a4260, 0x0e101c, 0x8fa4d4, tipo='mecha', var=.3); mat('capuz', 0x5c5a34, 0x1a1a10, 0xa8a468, .5, .7, 8, 'pano', var=.3); mat('debrum', 0xb48a48, 0x3e2810, 0xffdc98, .8, .4, 9); mat('calca', 0x363c56, 0x0e1020, 0x7c88b0, .4, .8, 9, 'pano', var=.15)
mat('tiras', 0x3c3444, 0x120e18, 0x9084a0, .6, .7, 9, 'pano'); mat('faixa', 0xa08444, 0x382810, 0xecd08c, .5, .8, 9, 'pano'); mat('pano1', 0x9c7a46, 0x3a2612, 0xe4c488, .4, .8, 8, 'pano'); mat('pano2', 0x525c80, 0x161a30, 0x9caad4, .4, .8, 8, 'pano'); mat('couro', 0x8a3e2a, 0x280e0a, 0xe09870, .7, .6, 9); mat('bronze', 0xd09a38, 0x40240a, 0xffe8a8, 1, .3, 9, 'martelado', met=.6)
mat('cris', 0x1244c0, 0x08103c, 0x4cb8f4, .8, tipo='cristal'); mat('cris2', 0x2490f8, 0x0c2c98, 0xb4f4ff, .8, tipo='cristal'); mat('garra', 0x23242c, 0x08080c, 0x9aa4c4, 1, .3); mat('pedra', 0x23262f, 0x0a0b10, 0x5c6474, .9, .5); mat('runa', 0x58c0ff, brilho=1); mat('tatu', 0x1668c4, brilho=.32); mat('cica', 0xb0483e, 0x6a2428, None, rug=.1); mat('preto', 0x24201e, 0x0a0808, 0x5a5048, .6, .5); mat('branco', 0xe8eef4, 0x8a98b0, None, rug=.05, var=0)
u, l, h, hd, yc = c.UA, c.LA, c.HA, c.HD, c.UC.y
# corpo do herói: tronco, braços, rosto e mãos (os dedos meio fechados, em garra)
gar = H.dedos((14, 34, 30), (6, 16, 18), 7)
def torso(p, n, w):   # mais seco e fibroso, como o modelo antigo
    q = gar(p, n, w); k = sm(l.x+.05, h.x-.02, abs(p.x))*(p.y > 1.3); return q+n*(.006*k)
rd = random.Random(4); den = lambda p: .016*math.sin(p.y*90+p.z*70)+.012*math.sin(p.z*150)
def pm(p, d): x = abs(p.x)+den(p)*1.6; return ('pata' if x > (l.x-.02 if U else l.x+.115) and p.y > 1.2 else 'pelb' if U and (p.y > 1.2 and x > u.x+.075 or p.z < -.005+den(p)*.6) else 'pele')
corpo = H.malha('Corpo', pm, lambda p, d: 'Leg' not in d and 'Foot' not in d and 'Toe' not in d and p.y > c.HI.y+.02 and not (U and p.y > 1.565), True, torso, .55)
def cor(p, n):
    x = abs(p.x)
    if p.y > 1.2 and x > .2: return (0x2c58b4, .45*sm(h.x+.10, h.x+.18, x)) if x > (l.x if U else l.x+.115) else (0xeef2ff, .55*sm(l.x-.02, l.x+.10, x+den(p)))
    if p.y > 1.6: k = max(math.exp(-((p-V((0, 1.675, .10))).length/.026)**2), .7*math.exp(-((V((x, p.y, p.z))-V((.052, 1.678, .066))).length/.028)**2)); return (0xc25848, .45*k)
pinta(corpo, cor); H.alvo(corpo)
pes = H.malha('Corpo', 'pe', lambda p, d: ('Foot' in d or 'Toe' in d or 'ball' in d or 'LowerLeg' in d) and p.y < .19, True, lambda p, n, w: p+n*.004, .5)
# calça: as próprias pernas do corpo, folgadas
def folga(p, n, w): k = sm(.10, .55, p.y); return p+n*(.012+.012*k+.004*math.sin(p.y*60+p.x*40))
H.malha('Corpo', 'calca', lambda p, d: .115 < p.y < 1.0 and abs(p.x) < .25 and 'Hand' not in d, True, folga, .5)
def cabeca():
    global wr
    H.malha('Eyes', 'branco', red=.4)
    for sg, m_ in ((1, 'runa'),): c.poe(esfera('iris', (sg*.0325, 1.6995, .0792), .0105, m_, (1, 1, .45)), 'Head')
    # tapa-olho no olho direito, com a tira em volta da cabeça
    eixo = lambda p: V((0, 1.71, 0)); H.alvo(corpo)
    o = prisma('tapa', [(-.020, .013), (.019, .015), (.022, 0), (.008, -.020), (-.008, -.021), (-.021, -.004)], .008, 'preto', None, .003, curva=lambda x, y, z: (-.034+x, 1.699+y, .094+z-abs(x+.004)*.45-max(0, -x)*.4)); c.poe(o, 'Head')
    def tira(a0, a1, y0, y1, n=22):
        P = []
        for i in range(n+1): a = math.radians(a0+(a1-a0)*i/n); y = y0+(y1-y0)*i/n; q, no = H.cola(V((math.sin(a)*.3, y, math.cos(a)*.3)), V((0, y, 0))); q and P.append((*(q+V((math.sin(a), 0, math.cos(a)))*.004), .0065))
        c.poe(tubo('tira', P, 'preto', 5, ach=.45), 'Head')
    tira(-15, 110, 1.712, 1.765); tira(-26, -110, 1.700, 1.70)
    # cabelo penteado para trás, rabo comprido amarrado, tranças do lado; barba cheia que termina em duas pontas amarradas
    f = c.fc = c.HD+V((0, .105, .012)); O, R_ = (0, 1.722, -.024), (.090, .102, .110); wr = lambda p: {'Head': sm(1.44, 1.64, p.y), 'UpperChest': 1-sm(1.44, 1.64, p.y)}
    c.poe(carne('cb0', [((0, 1.746, -.026), .080, (0, 1.715, -.044), .084, (1, .96, 1.1)), ((0, 1.65, -.062), .060, (0, 1.62, -.060), .050, (1.1, 1, .8))], 'cab0', .012, 3, 520), 'Head'); P = []
    for el, n_ in ((80, 7), (64, 13), (48, 17), (30, 19), (12, 19), (-6, 16), (-24, 13)):
        for i in range(n_):
            az = -180+360*(i+.5*(el % 36 == 12))/n_+rd.uniform(-4, 4)
            if abs(az) < (66 if el < 46 else 40 if el < 60 else 0): continue
            p, n = casca(O, R_, az, el); P.append((p, tang(n, (-p.x*2.5, -.10-.5*(el < 20), -1), .10), n, 1))
    for i in range(19): az = -66+7.3*i; p, n = casca(O, R_, az, 49-.0052*az*az+rd.uniform(-1, 3)); P.append((p-n*.001, tang(n, (-p.x*1.5, .30, -1), .20), n, 1.05))
    c.poe(mechas('mec', P, 'cab', .110, .020, .10, .10, 5, seed=8, sobe=.08), 'Head'); P = []
    for i in range(30): a = rd.uniform(-1.25, 1.25)+PI; v = rd.random(); n = V((math.sin(a), 0, math.cos(a))); P.append((V((math.sin(a)*.040, 1.745-.17*v, -.105-.055*sm(0, .5, v)+math.cos(a)*.018)), (math.sin(a)*.14, -1, -.10+.05*v), n))
    c.poe(mechas('rab', P, 'cab', .190, .026, .0, .07, 5, seed=18, sobe=.05), wr)
    c.poe(torno('elr', [(.026, -.013), (.037, -.007), (.037, .007), (.026, .013)], 'couro', 14, (0, 1.762, -.122), (1, .8), eixo=(0, .7, -.7)), 'Head')
    for sg in (1, -1):
        for dx, r_, y1 in ((0, .0150, 1.47), (.014, .0115, 1.53)): c.poe(trancas([(sg*(.080+dx*.6), 1.770, .020-dx*2), (sg*(.099+dx*.5), 1.70, -.004-dx*2), (sg*(.099+dx*.6), 1.62, .020-dx*1.5), (sg*(.090+dx), 1.55, .056-dx*1.5), (sg*(.084+dx), y1, .084-dx)], r_, 'cabt', 5), wr); c.poe(torno('at', [(.008, -.010), (.0145, -.007), (.0145, .007), (.008, .010)], 'bronze', 10, (sg*(.084+dx), y1+.004, .084-dx)), wr)
    c.poe(carne('bb0', [((0, f.y-.080, f.z+.054), .044, (0, f.y-.15, f.z+.066), .034, (1.3, 1, .8)), ((.060, f.y-.030, f.z+.018), .022, (.046, f.y-.088, f.z+.046), .030, 's')], 'cab0', .011, 2, 360), wr); P = []
    for el, comp, n_ in ((-68, 1.15, 9), (-52, 1.10, 13), (-37, .92, 15), (-23, .74, 16), (-10, .60, 14)):
        for i in range(n_):
            az = -76+152*(i+.5)/n_+rd.uniform(-3, 3)
            if el > -30 and abs(az) < 27: continue
            p, n = casca((0, f.y-.028, f.z+.012), (.077, .084, .082), az, el); P.append((p, (math.sin(math.radians(az))*.10-p.x*.8, -1, .14), (n+V((0, .2, .5))).normalized(), comp*(1.15-.4*abs(az)/80)))
    c.poe(mechas('bar', P, 'cab', .125, .021, .05, .06, 5, seed=6, sobe=.06), wr); P = []
    for sg in (1, -1):
        for k in range(5): P.append((V((sg*(.005+.008*k), f.y-.036-.002*k, f.z+.101-.004*k)), (sg*(1-.08*k), -.38-.22*k, .10-.05*k), (sg*.3, .4, 1), 1-.08*k))
    c.poe(mechas('big', P, 'cab', .078, .015, .22, .04, 5, seed=2, sobe=.10), 'Head'); P = []
    for sg in (1, -1):
        for k in range(3): x = .012+.014*k; q, n = H.cola(V((sg*x, f.y+.019+.003*k, .4)), V((sg*x*.6, f.y+.017, 0))); q = q if q else V((sg*x, f.y+.02, f.z+.09)); sg*x > -.012 and P.append((q+V((0, 0, .006-.001*k)), (sg, .40-.18*k, -.12-.14*k), (0, .35, 1), 1-.06*k))
    c.poe(mechas('sob', P, 'cab', .038, .0115, .1, .03, 4, seed=8, sobe=.10, var=.1), 'Head')
    for sg in (1, -1):
        x = sg*.030; c.poe(torno('am', [(.014, -.018), (.0205, -.013), (.0185, 0), (.0205, .013), (.014, .018)], 'couro', 12, (x, f.y-.245, f.z+.088)), wr); P = [(V((x+.006*k, f.y-.170, f.z+.086)), (-.03*k, -1, .02), (k*.5, .1, 1), .75) for k in (-2, -1, 0, 1, 2)]+[(V((x+.005*k, f.y-.252, f.z+.088)), (.10*k, -1, .03), (k*.5, .1, 1), .85) for k in (-2, -1, 0, 1, 2)]
        c.poe(mechas('pt', P, 'cab', .110, .017, .0, .03, 5, seed=7, sobe=.10), wr)
mat('cabt', 0xc8d0e6, 0x505a86, 0xffffff, .9, .7, 12, 'pelo', var=.15)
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
P = []; Q1 = []
if not U:   # pelo branco no cotovelo que escurece até o pulso, em fileiras
    for lin in range(6):
        for i in range(11): a = 2*PI*(i+.5*(lin % 2))/11+rd.uniform(-.12, .12); x = l.x+.010+.036*lin; r = .049-.115*max(0, x-l.x-.03); n = V((.1, math.sin(a), math.cos(a))); (P if lin < 4 else Q1).append((V((x, l.y+n.y*r, l.z+n.z*r)), (1.5, n.y*.30, n.z*.30), n, 1.1-.05*lin))
    c.par(mechas('pa', P, 'pelo', .070, .016, .06, .14, 4, seed=3, sobe=.10), 'LeftLowerArm'); c.par(mechas('pb', Q1, 'escura', .066, .014, .06, .14, 4, seed=5, sobe=.10), 'LeftLowerArm')
def cristal(p, d, comp, r, m, w): c.par(ponta_(p, d, comp, r, m, 4, .55), w)
for x, a, k, r in ((.10, 200, .20, .034), (.12, 160, .16, .028), (.145, 235, .14, .025), (.16, 185, .12, .021)): a = math.radians(a); d = V((-.75, math.sin(a)*.2+.55, math.cos(a)*.9)); cristal((l.x+x, l.y+.020, l.z+math.cos(a)*.034), d, k, r, 'cris2', 'LeftLowerArm')
for dn, k in (('Index', .050), ('Middle', .054), ('Ring', .050), ('Little', .042), ('Thumb', .044)):
    p, d = H.ponta('Left', dn); c.par(tubo('ga', [(*(p-d*.020), .0105), (*(p-d*.002), .0098), (*(p+d*k*.55+V((-.004, -.006, 0))), .006), (*(p+d*k+V((-.012, -.016, 0))), .0008)], 'garra', 6, 8), 'LeftHand')
# ombros: pele branca, manto de pelo nas costas, capuz caído e os cristais grandes
def wm(p): d = c.wcapa(p); return d
P = []
for lin, (r_, y0, n_, k) in enumerate(((1.16, -.055, 34, 1.15), (1.02, -.010, 32, 1.05), (.84, .035, 28, .95))):   # ombros e costas, em três fileiras (a de cima cobre a raiz da de baixo)
    for i in range(n_):
        az = 58+244*(i+.5)/n_+rd.uniform(-4, 4); a = math.radians(az); n = V((math.sin(a), .55, math.cos(a))).normalized(); P.append((V((math.sin(a)*.225*r_, u.y+.060+y0-.03*abs(math.sin(a)), math.cos(a)*.135*r_-.035)), (math.sin(a)*1.0, -.62, math.cos(a)*.75-.1), n, k))
c.poe(mechas('manto', P, 'pelo', .150, .034, .42, .16, 5, seed=9, sobe=.10), lambda p: {'UpperChest': .62, ('Left' if p.x > 0 else 'Right')+'Shoulder': .38} if abs(p.x) > .07 else {'UpperChest': 1}); P = []
for lin in range(6):
    v = lin/5; n_ = 13-lin
    for i in range(n_): a = -1+2*(i+.5)/n_+rd.uniform(-.06, .06); L_ = .200*(1-.50*v); P.append((V((a*L_, 1.470-.33*v, -.128-.050*(1-a*a)-.012*v)), (a*.18-a*v*.30, -1.5, -.26+.16*v), (a*.7, .25, -1), 1+.12*v))
c.poe(mechas('cos', P[::-1], 'pelo', .225, .044, .0, .10, 5, seed=14, sobe=.07), lambda p: {'UpperChest': sm(1.05, 1.35, p.y), 'Chest': .5*(1-sm(1.05, 1.35, p.y)), 'Spine': .5*(1-sm(1.0, 1.3, p.y))})
P1 = [(0, 1.590, -.125), (.070, 1.590, -.105), (.118, 1.572, -.035), (.118, 1.525, .050), (.098, 1.440, .118), (.078, 1.330, .158)]; W1 = [.115, .125, .125, .115, .085, .030]; WG = lambda p: {'UpperChest': .78, 'LeftShoulder': .22} if p.x > .05 else {'UpperChest': 1}
def lapela(k, e, dob, f0):   # pano do capuz caído: dobra grossa em volta do pescoço que desce em ponta no peito
    T = suave([(*p, w) for p, w in zip(P1, W1)], 25)
    def f(a, b):
        x, y, z, w = T[min(24, round(a*24))]; o = V((x, 0, z+.02)); o = o.normalized() if o.length > .01 else V((0, 0, -1)); t = b*b*.35+b*.65; q = V((x, y, z))-o*.020*k+o*(w*k*t)+V((0, .030*math.sin(PI*min(1, b*1.25))-w*.62*k*t+e, 0)); q += (o+V((0, .6, 0)))*(dob*math.sin(b*13+a*5+f0)*(.4+.6*math.sin(PI*b))); return q
    return f
c.par(pano('gola', lapela(1.0, 0, .006, 0), 24, 9, 'capuz', .014), WG); c.par(pano('gola2', lapela(.62, .018, .004, 2), 24, 6, 'capuz', .014), WG); g_ = lapela(1.0, 0, .006, 0); c.par(tubo('deb', [(*g_(i/24, 1), .0070) for i in range(25)], 'debrum', 5), WG); g_ = lapela(.62, .018, .004, 2); c.par(tubo('deb2', [(*g_(i/24, 1), .0050) for i in range(25)], 'debrum', 4), WG)
c.poe(carne('cpz', [((.05, 1.545, -.150), .062, (-.05, 1.545, -.150), .062, (1.2, .9, .8)), ((.03, 1.49, -.185), .060, (-.03, 1.49, -.185), .060, (1.2, 1, .7)), ((0, 1.44, -.195), .040, (0, 1.38, -.195), .012)], 'capuz', .012, 3, 700, .006), 'UpperChest')
def chifre(P, m, w, n=6):
    if U: P = [(.13+(x-.13)*.80, 1.50+(y-1.50)*.80-abs(z+.09)*.1, z-max(0, y-1.50)*.75-.02, r*.95) for x, y, z, r in P]
    c.par(lamina(P, m, 9 if len(P) > 4 else 6, .40, (0, 0, 1), .32), w)
ws = (lambda p: {'UpperChest': .9, 'LeftShoulder': .1}) if U else (lambda p: {'UpperChest': .55, 'LeftShoulder': .45})   # no urso (curvado) os cristais ficam presos nas costas e inclinados para trás
chifre([(.13, 1.51, -.085, .050), (.25, 1.550, -.100, .062), (.352, 1.655, -.105, .052), (.418, 1.79, -.100, .036), (.445, 1.945, -.085, .002)], 'cris', ws); chifre([(.14, 1.535, -.07, .018), (.195, 1.60, -.075, .027), (.205, 1.69, -.08, .001)], 'cris2', ws); chifre([(.15, 1.42, -.12, .024), (.27, 1.385, -.145, .040), (.38, 1.395, -.150, .024), (.475, 1.43, -.140, .001)], 'cris', ws); chifre([(.12, 1.46, -.14, .016), (.19, 1.50, -.20, .027), (.23, 1.56, -.245, .001)], 'cris2', ws)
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
    a = -2.75+5.5*u_; co = .14+.20*sm(.25, .95, u_)-.05*sm(.0, .25, .25-u_); r = .186+(.018 if U else .055)*v_+(.010*math.sin(a*7)*v_ if U else 0); co += .10 if U else 0; return (math.sin(a)*r*.98+0, y+.030-co*v_, math.cos(a)*r*(.86+(.16*v_ if U else 0))-.010+.010*math.sin(a*6)*v_)
c.poe(pano('sai', sai, 34 if U else 22, 6, 'pano2', .010, .06, 3), (lambda p: c.wb(p, .10)) if U else ws_)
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
P = [(V((c.FO.x+.010+math.sin(a)*.046, .150-.02*(i % 2), c.FO.z+math.cos(a)*.050)), (math.sin(a)*.42, -1.2, math.cos(a)*.42), (math.sin(a), .2, math.cos(a))) for i, a in enumerate([2*PI*i/20 for i in range(20)])]; c.par(mechas('pp', P, 'pelo', .078, .016, .1, .12, 4, seed=2, sobe=.08), 'LeftLowerLeg')
# pés de fera com garras
for i in range(4): x = c.TO.x-.034+.026*i; c.par(tubo('gp', [(x, .022, c.TO.z+.055-.007*abs(i-1), .014), (x, .026, c.TO.z+.080-.007*abs(i-1), .012), (x+.002, .016, c.TO.z+.110-.007*abs(i-1), .007), (x+.003, .003, c.TO.z+.130-.008*abs(i-1), .001)], 'garra', 6, 8), 'LeftToes')
c.par(torno('tn', [(0, .010), (.018, .009), (.024, .002), (.022, -.006)], 'faixa', 10, (c.FO.x+.02, .105, c.FO.z+.055), eixo=(.2, .7, .7)), 'LeftFoot')
# cauda curta (o modelo antigo já tinha)
c.poe(tubo('cau', [(0, y+.02, -.120, .026), (0, y-.05, -.190, .028), (.01, y-.15, -.270, .026), (.02, y-.25, -.365, .022), (.03, y-.32, -.470, .024), (.03, y-.35, -.560, .004)], 'calca', 7, 16), lambda p: {'Hips': 1}); c.poe(lamina([(.026, y-.30, -.435, .036), (.03, y-.335, -.515, .036), (.03, y-.37, -.63, .036)], 'cris', 5, .7), 'Hips')
if __name__ == '__main__' and not U: C.fecha()
