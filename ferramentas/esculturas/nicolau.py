# Nicolau Andarilho (F7) no corpo padrão do jogo, com as proporções do modelo antigo (2,2 m, tronco de barril, braços e mãos enormes, pernas curtas).
# Tudo é esculpido no tamanho do herói e a função molda() leva para as medidas dele. python3 nicolau.py -> modelos/chefe_nicolau.json
import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
from heroi import *
C = c = Hum('nicolau', 'homem'); H = Heroi(c); pel = H.img('Corpo', 1.5); rd = random.Random(7)
mat('pele', 0, 0x7a4a48, None, img=pel, tom=0xdcb09c, var=.08, rug=.12, pinta=1); mat('gelo', 0x2f9be8, 0x0c3a90, 0xd8f8ff, 1, .8, 7, 'martelado', met=.3, var=.3, glow=(0x7fe6ff, 7, .085), pinta=1); mat('gelo2', 0x2c8fe6, 0x0b2f86, 0xc4f4ff, .8, tipo='cristal')
mat('juba0', 0x24262f, 0x0c0d13, None, .6, 1, 12, 'pelo'); mat('juba', 0x434652, 0x101218, 0xa9bccf, tipo='mecha', var=.40); mat('barba', 0x4c505c, 0x12141b, 0xc4d4e2, tipo='mecha', var=.40); mat('pelo0', 0x8fa0ba, 0x3c4866, None, .5, .8, 9, 'pelo'); mat('pelo', 0xdce6f2, 0x5a6a90, 0xffffff, tipo='mecha', var=.25)
mat('ferro', 0x3f5270, 0x10182a, 0xa8c4e6, 1, .45, 8, 'martelado', met=.55, var=.3, mancha=(0x24324a, .5, 5)); mat('aco', 0xa9b8cc, 0x323c50, 0xffffff, 1, .3, 8, 'martelado', met=.75); mat('tinta', 0xeaf4ff, 0x9ab4d4, None, rug=.1, var=.08); mat('runa', 0x3cbcff, brilho=.8)
mat('couro', 0x8a4a26, 0x2a100a, 0xe0a068, .9, .5, 9, var=.3); mat('couro2', 0x4a2a1e, 0x160a08, 0xa06a48, .8, .55, 9, var=.3); mat('avental', 0x96542c, 0x32140c, 0xe0a474, .6, .6, 8, 'pano', var=.3, pinta=1); mat('calca', 0x2c3c62, 0x0c1024, 0x6a84b8, .4, .7, 9, 'pano', var=.3, pinta=1); mat('azul', 0x2560c8, 0x0a1a50, 0x90c0ff, .9, .4, 9)
mat('osso', 0xeee0bc, 0x5a4026, 0xffffff, .9, .3, 9, mancha=(0xb08c54, .45, 5)); mat('corr', 0x5a6684, 0x12141e, 0xd0e0ff, 1, .3, met=.4); mat('bota', 0x5a3420, 0x180c08, 0xb88058, .9, .55, 9, var=.3); mat('branco', 0xf0f6fc, 0x90a0b8, None, rug=.05, var=0); mat('olho', 0x38b8ff, brilho=1); mat('preto', 0x10121a, 0x040408, None)
u, l, h, hd, yc, y = c.UA, c.LA, c.HA, c.HD, c.UC.y, c.HI.y; WC = lambda p: {'Chest': .6, 'UpperChest': .4}
# corpo do herói: rosto, pescoço, braços e mãos fechadas em garra de agarrar; o braço esquerdo vira gelo do cotovelo para baixo
gar = H.dedos((26, 38, 26), (8, 16, 14), 3); ang = lambda p: math.atan2(p.y-u.y, p.z-u.z)
serra = lambda p: .030*math.sin(ang(p)*4)+.016*math.sin(ang(p)*9+1)
def pm(p, d): return 'gelo' if p.x > l.x-.035+serra(p) and p.y > 1.2 else 'couro2' if abs(p.x) < .205 and p.y < 1.545 else 'pele'   # camisa de couro por baixo do colete
corpo = H.malha('Corpo', pm, lambda p, d: 'Leg' not in d and 'Foot' not in d and 'Toe' not in d and (p.y > 1.42 or abs(p.x) > .17), True, lambda p, n, w: gar(p, n, w)-n*(.016*sm(.15, .19, abs(p.x))*(1-sm(.25, .31, abs(p.x)))), .75); H.alvo(corpo); f = c.fc = c.HD+V((0, .105, .012))
def cor(p, n):   # frio no nariz e nas bochechas; gelo subindo pelo braço; juntas dos dedos avermelhadas
    if p.y > 1.60 and abs(p.x) < .12: k = max(math.exp(-((p-V((0, f.y-.030, f.z+.105))).length/.028)**2), .75*math.exp(-((V((abs(p.x), p.y, p.z))-V((.052, f.y-.028, f.z+.070))).length/.030)**2)); return (0xc2503e, .62*k)
    if p.x > .2: k = sm(l.x-.15, l.x-.02, p.x+serra(p)*.6); return (0x8fd4f4, .85*k) if p.x < l.x-.02 else (0xbdf2ff, .55*sm(h.x+.03, h.x+.16, p.x))
    if p.x < -.2: return (0xb4604e, .45*sm(h.x+.05, h.x+.11, -p.x))
pinta(corpo, cor)
H.malha('Eyes', 'branco', red=.4)
for sg in (1, -1): c.poe(esfera('iris', (sg*.0325, 1.6995, .0790), .0108, 'olho', (1, 1, .45)), 'Head')
# lascas de gelo que crescem no antebraço, no cotovelo e nos nós dos dedos
for x, a, q, r in ((.02, 150, .19, .034), (.06, 118, .16, .029), (.10, 168, .15, .027), (.045, 205, .13, .025), (.14, 138, .12, .021), (.17, 108, .09, .017), (-.01, 92, .12, .023), (.12, 80, .09, .017), (.085, 142, .20, .026)): a = math.radians(a); c.poe(ponta_((l.x+x, l.y+math.sin(a)*.034, l.z+math.cos(a)*.034), (-.55, math.sin(a)+.15, math.cos(a)), q, r, 'gelo2'), 'LeftLowerArm')
for z in (.036, .012, -.012, -.034): c.poe(ponta_((h.x+.096, h.y+.008, h.z+z), (.45, 1, 0), .055, .015, 'gelo2', 4), 'LeftHand')
for i in range(13): a = 2*PI*i/13+rd.uniform(-.2, .2); c.poe(ponta_((l.x-.055+rd.uniform(-.02, .03), l.y+math.sin(a)*.046, l.z+math.cos(a)*.044), (-1, math.sin(a)*.38, math.cos(a)*.38), rd.uniform(.05, .10), .015, 'gelo2', 4, .5), ['LeftUpperArm', 'LeftLowerArm'])
# punho direito: braçadeira de couro com aros de aço e pele de bicho
so = lambda o, w: (c.poe(esp(o), w), bpy.data.objects.remove(o))   # só do lado direito
SB = [(l.x+.080, .049, .050), (l.x+.095, .053, .054), (l.x+.14, .049, .051), (l.x+.19, .041, .044), (h.x-.012, .037, .041)]; so(c.loft([(a, b, e, 0, l.z-u.z) for a, b, e in SB], 'couro', 16, esp=.010, M=c.MB), 'RightLowerArm')
for x, r in ((l.x+.092, .056), (h.x-.018, .042)): so(c.loft([(x-.012, r-.004, r-.003, 0, l.z-u.z), (x-.007, r+.004, r+.005, 0, l.z-u.z), (x+.007, r+.004, r+.005, 0, l.z-u.z), (x+.012, r-.004, r-.003, 0, l.z-u.z)], 'aco', 16, esp=.008, M=c.MB), 'RightLowerArm')
P = [(V((l.x+.086, l.y+math.sin(a)*.047, l.z+math.cos(a)*.048)), (-.75, math.sin(a)*.8, math.cos(a)*.8), (-.1, math.sin(a), math.cos(a))) for a in [2*PI*i/26 for i in range(26)]]; so(mechas('pb', P, 'pelo', .062, .012, .1, seed=5, sobe=.12), 'RightLowerArm')
# colete de couro (barriga de barril), costuras e tiras nas costas
S = [(y+.075, .150, .128, 0, -.006), (y+.13, .160, .142, 0, .004), (c.CH.y-.01, .166, .148, 0, .006), (c.CH.y+.07, .172, .142, 0, .0), (yc+.01, .182, .134, 0, -.012), (yc+.08, .176, .122, 0, -.022), (yc+.14, .150, .112, 0, -.03), (yc+.185, .118, .098, 0, -.036), (yc+.225, .092, .086, 0, -.030)]
c.v(c.loft([tuple(q) for q in suave(S, 14)], 'couro2', 28, esp=.012, rel=lambda a, y_: -.007*math.exp(-(math.sin(a)/.05)**2)+.004*math.cos(a*2))); c.v(c.friso(0, 'couro', .010)); c.v(c.friso(-1, 'couro', .012))
for sg in (1, -1):
    c.v(prisma('sus', [(-.016, .16), (.016, .16), (.020, -.20), (-.020, -.20)], .012, 'couro', None, .003, curva=lambda x, y_, z, sg=sg: (sg*(.05+.18*max(0, y_)*1.0)+x, yc-.02+y_, -.164+z+.18*max(0, y_)**1.4*2-.05*max(0, -y_-.1))))
    # suspensório da frente com fivela de aço
    T = [(.112, y+.085, .118), (.114, c.CH.y-.02, .130), (.108, c.CH.y+.06, .128), (.098, yc-.03, .126)]; c.v(tubo('sf', [(sg*a, b, e, .017) for a, b, e in T], 'couro', 6, 9, .40, (0, 0, 1))); c.v(prisma('ff', [(-.024, .020), (.024, .020), (.024, -.020), (-.024, -.020)], .014, 'aco', TM((sg*.114, c.CH.y+.0, .143), y=sg*32), .005)); c.v(prisma('ff2', [(-.012, .010), (.012, .010), (.012, -.010), (-.012, -.010)], .020, 'couro2', TM((sg*.114, c.CH.y+.0, .144), y=sg*32), .003))
c.v(carne('bol', [((-.045, y+.085, -.150), .042, (.045, y+.085, -.150), .042, (1, 1.05, .7)), ((0, y+.115, -.160), .034)], 'couro', .012, 3, 320)); c.v(tubo('bolt', [(-.075, y+.12, -.150, .008), (0, y+.085, -.196, .009), (.075, y+.12, -.150, .008)], 'couro2', 5, 8))
# faixa larga sobre o peito, peitoral de aço em bico com pedra de gelo e a caveira de carneiro
c.v(c.loft([(yc-.030, .182, .138, 0, -.006), (yc-.025, .191, .147, 0, -.006), (yc+.040, .196, .146, 0, -.012), (yc+.046, .186, .136, 0, -.012)], 'couro', 28, esp=.012)); c.v(c.friso(0, 'aco', .008)); c.v(c.friso(-1, 'aco', .008))
for sg in (1, -1):
    c.v(prisma('gb', [(0, .058), (sg*.050, .078), (sg*.128, .042), (sg*.140, .004), (sg*.060, -.026), (0, -.062)][::sg], .034, 'ferro', TM((0, yc+.018, .164), x=-6), .008, curva=lambda x, y_, z: (x, y_, z-abs(x)**1.5*1.0)))
    BR = [(0, .058), (.050, .078), (.128, .042), (.140, .004), (.060, -.026), (0, -.062)]; c.v(tubo('gr', [(*(TM((0, yc+.018, .164), x=-6)@V((sg*a, b, .020-a**1.5))), .0065) for a, b in BR], 'aco', 5))
    c.v(esfera('pin', (sg*.158, yc+.008, .112), .017, 'aco', (1, 1, 1)))
c.v(prisma('gc', [(-.034, .070), (.034, .070), (.058, .022), (.028, -.054), (0, -.086), (-.028, -.054), (-.058, .022)], .040, 'aco', TM((0, yc+.024, .176), x=-6), .009)); c.v(esfera('gd', (0, yc+.026, .198), .030, 'runa', (.85, 1.25, .5), 1))
M = TM((0, yc-.152, .176), x=8, e=.176); cr = carne('cav', [((0, .72, 0), .30, (0, .52, .02), .26, (1, 1, .55)), ((0, .50, .03), .22, (0, -.02, .06), .13, (1, 1, .62)), ((.20, .66, .02), .12, (.24, .52, .02), .08, 's'), ((.05, -.05, .06), .08, (.05, -.16, .05), .05, 's'), ((.06, .76, .10), .07, (.20, .64, .13), .055, 's')], 'osso', .026, 3, 900); c.poe(poe(cr, M), WC)
for sg in (1, -1):
    c.poe(poe(esfera('orb', (sg*.150, .53, .155), .088, 'preto', (.95, 1.15, .55)), M), WC); c.poe(poe(esfera('orl', (sg*.150, .53, .190), .040, 'runa', (1, 1, .5), 1), M), WC); c.poe(poe(tubo('nar', [(sg*.045, .14, .165, .030), (sg*.03, -.02, .155, .012)], 'preto', 5), M), WC)
    c.poe(poe(tubo('ccv', [(sg*.20, .82, 0, .125), (sg*.46, .99, .0, .115), (sg*.72, .92, .05, .092), (sg*.83, .66, .12, .062), (sg*.74, .46, .19, .004)], 'osso', 9, 21, aneis=.055), M), WC)
    for k in range(3): c.poe(poe(tubo('dte', [(sg*(.022+.032*k), -.16+.03*k, .10-.01*k, .020), (sg*(.022+.032*k), -.225+.03*k, .10-.01*k, .012)], 'osso', 5), M), WC)
c.v(tubo('ct', [(-.12, yc-.005, .145, .0085), (-.06, yc-.050, .166, .0085), (0, yc-.065, .176, .0085), (.06, yc-.050, .166, .0085), (.12, yc-.005, .145, .0085)], 'corr', 5, 15, aneis=.30))
# gola de ferro que sobe dos dois lados do pescoço, com espiral branca, e ombreiras redondas em camadas sobre pele de bicho
WO = lambda p: {'LeftShoulder': .72, 'UpperChest': .28}
def gola(a, b):   # a 0..1 = da frente para trás; b 0..1 = da base até a borda de cima (aberta para fora)
    t = math.radians(24+138*a); e = math.sin(PI*min(1, a*1.05)); r = 1+.30*b; return (math.sin(t)*(.150+.030*b)*r**.4+.012*b, u.y+.052+.012*e+(.075+.075*e)*b, math.cos(t)*(.118+.036*b)-.040)
c.par(pano('gol', gola, 16, 5, 'ferro', .020), WO)
for q in ([gola(i/16, 1) for i in range(17)], [gola(i/16, 0) for i in range(17)], [gola(0, i/5) for i in range(6)], [gola(1, i/5) for i in range(6)]): c.par(tubo('gof', [(*p, .0125) for p in q], 'aco', 6), WO)
def espiral(fn, a0, b0, ra, rb, volta, larg, w, folga=.012, m='tinta'):
    P = []
    for i in range(24): t = i/23; an = volta*2*PI*t; R = 1-.88*t; a_1, b_1 = a0+math.cos(an)*ra*R, b0+math.sin(an)*rb*R; p = V(fn(a_1, b_1)); e = .002; n_ = (V(fn(a_1+e, b_1))-p).cross(V(fn(a_1, b_1+e))-p).normalized(); n_ = n_ if n_.dot(p-V((p.x*.3, u.y-.2, p.z*.3))) > 0 else -n_; P.append((*(p+n_*folga), larg*(1-.45*t)))
    c.par(tubo('esp', P, m, 4, None, .5), w)
espiral(gola, .33, .52, .13, .34, 1.4, .0085, WO); espiral(gola, .72, .52, .12, .34, -1.4, .0085, WO)
WD = lambda p: {'LeftUpperArm': .34, 'LeftShoulder': .66}; c0 = V((u.x+.030, u.y+.022, u.z+.004)); RO = .128
def cupula(cam):   # calota com o polo para fora e para cima; a = volta, b = do polo à borda
    k = 1-.085*cam; q = Matrix.Rotation(math.radians(-36-19*cam), 3, 'Z'); o_ = c0+V((.034*cam, -.034*cam, 0)); lim = 1.50 if cam == 0 else 1.62
    return lambda a, b: o_+q@V((math.sin(b*lim)*math.cos(a*2*PI)*RO*k*1.04, math.cos(b*lim)*RO*k*1.0, math.sin(b*lim)*math.sin(a*2*PI)*RO*k*1.20))
for cam, m_ in ((2, 'couro'), (1, 'ferro'), (0, 'ferro')):
    g = cupula(cam); b0 = 0 if cam == 0 else .62; c.par(pano('omb', lambda a, b: g(a, b0+(1-b0)*b), 22, 7 if cam == 0 else 3, m_, .014), WD); c.par(tubo('omf', [(*g(i/22, 1), .0105) for i in range(23)], 'aco', 6), WD)
g = cupula(0); espiral(lambda a, b: g(a, b), .50, .62, .10, .27, 1.5, .0085, WD, .010); espiral(lambda a, b: g(a, b), .22, .66, .075, .24, -1.4, .0075, WD, .010); espiral(lambda a, b: g(a, b), .78, .66, .075, .24, 1.4, .0075, WD, .010)
for i in range(8): p = V(g(i/8+.06, .90)); c.par(esfera('reb', p+(p-c0).normalized()*.008, .0085, 'aco', sub=1), WD)
P = []
for i in range(58): a = rd.uniform(-.2, PI+.2); n = V((.25, math.sin(a), math.cos(a))).normalized(); P.append((V((u.x+rd.uniform(.055, .095), u.y+math.sin(a)*.064, u.z+math.cos(a)*.070)), V((1.2, math.sin(a)*.5, math.cos(a)*.5)), n))
c.par(mechas('pel', P, 'pelo', .098, .018, .30, .25, seed=3, sobe=.08), lambda p: {'LeftUpperArm': .7, 'LeftShoulder': .3}); P = []
for i in range(84): a = math.radians(rd.uniform(26, 334)); b_1 = rd.random(); n = V((math.sin(a), .45, math.cos(a))).normalized(); P.append((V((math.sin(a)*(.150-.02*b_1), u.y+.062+.016*b_1, math.cos(a)*(.125-.02*b_1)-.040)), V((math.sin(a), -.55, math.cos(a))), n))
c.poe(mechas('peg', P, 'pelo', .092, .020, .40, .25, seed=6, sobe=.10), lambda p: {'UpperChest': .7, ('Left' if p.x > 0 else 'Right')+'Shoulder': .3} if abs(p.x) > .05 else {'UpperChest': 1})
# cabeça: juba penteada para trás e barba cheia de carvão com pontas de geada, duas tranças com anéis de aço
wh = lambda p: {'Head': sm(1.47, 1.62, p.y), 'UpperChest': 1-sm(1.47, 1.62, p.y)}; wr = lambda p: {'Head': .35+.65*sm(1.44, 1.62, p.y), 'UpperChest': .65*(1-sm(1.44, 1.62, p.y))}
c.poe(carne('jub', [((0, 1.752, -.034), .092, (0, 1.72, -.052), .098, (1, .92, 1.06)), ((.070, 1.69, -.040), .040, (.074, 1.60, -.030), .040, 's'), ((0, 1.62, -.085), .092, (0, 1.53, -.095), .080, (1.25, 1, .8))], 'juba0', .014, 3, 700), wh); P = []; O, R_ = (0, 1.728, -.030), (.104, .112, .116)
for el in (78, 60, 42, 24, 6, -12, -30):
    k = max(6, int(24*math.cos(math.radians(el))))
    for i in range(k):
        az = -180+360*(i+.5*(el % 36 == 6))/k+rd.uniform(-5, 5)
        if abs(az) < (62 if el < 50 else 34 if el < 70 else 0): continue
        p, n = casca(O, R_, az, el); P.append((p, tang(n, (math.sin(math.radians(az))*.25, -.30-.5*(el < 20), -1), .32), n, 1+.35*(el < 15)))
for i in range(21): az = -64+6.4*i; p, n = casca(O, R_, az, 51-.0045*az*az+rd.uniform(-2, 4)); P.append((p-n*.002, tang(n, (math.sin(math.radians(az))*.45, .55, -1), .38), n, 1.0))   # topete que nasce na testa
c.poe(mechas('juba', P, 'juba', .128, .024, .30, .16, 5, seed=11, sobe=.13), wh); P = []
for i in range(40): az = 180+rd.uniform(-95, 95); p, n = casca((0, 1.60, -.070), (.112, .10, .070), az, rd.uniform(-45, 25)); P.append((p, tang(n, (math.sin(math.radians(az))*.3, -1, -.25), .22), n))
c.poe(mechas('jubb', P, 'juba', .165, .027, .12, .15, 5, seed=13, sobe=.08), wh)
c.poe(carne('bb0', [((0, f.y-.085, f.z+.052), .052, (0, f.y-.19, f.z+.066), .046, (1.35, 1, .8)), ((0, f.y-.18, f.z+.066), .042, (0, f.y-.32, f.z+.070), .014, (1.3, 1, .8)), ((.062, f.y-.030, f.z+.018), .026, (.052, f.y-.095, f.z+.046), .036, 's')], 'juba0', .012, 2, 420), wr); P = []
for lin, (el, comp, k) in enumerate(((-70, 1.30, 10), (-54, 1.35, 13), (-39, 1.15, 16), (-25, .95, 17), (-12, .75, 16))):   # de baixo para cima: cada fileira cobre a raiz da outra
    for i in range(k):
        az = (-78+156*(i+.5)/k)+rd.uniform(-4, 4)
        if el > -30 and abs(az) < 26: continue
        p, n = casca((0, f.y-.030, f.z+.012), (.082, .092, .086), az, el); P.append((p, (math.sin(math.radians(az))*.30, -1, .20+.10*math.cos(math.radians(az))), (n+V((0, .2, .5))).normalized(), comp*(1.25-.5*abs(az)/80)))
for i in range(13): x = -.042+.007*i; P.append((V((x, f.y-.17-.02*(i % 2), f.z+.104-abs(x)*.4)), (x*2.5, -1, .06), (x*4, .1, 1), 1.15))
c.poe(mechas('barba', P, 'barba', .150, .024, .10, .10, 5, seed=4, sobe=.07), wr); P = []
for sg in (1, -1):   # bigode e sobrancelhas
    for k in range(6): k *= .62; P.append((V((sg*(.006+.013*k), f.y-.036-.004*k, f.z+.103-.006*k)), (sg*(1-.10*k), -.45-.24*k, .10-.05*k), (sg*.3, .4, 1), 1-.10*k))
c.poe(mechas('big', P, 'barba', .115, .019, .22, .04, 5, seed=2, sobe=.10), 'Head'); P = []
for sg in (1, -1):
    for k in range(4):
        x = .010+.013*k; q, n = H.cola(V((sg*x, f.y+.020+.0030*k, .4)), V((sg*x*.6, f.y+.018, 0))); q = q if q else V((sg*x, f.y+.02, f.z+.09)); P.append((q+V((0, 0, .008-.001*k)), (sg, .42-.16*k, -.12-.13*k), (0, .35, 1), 1-.06*k))
c.poe(mechas('sob', P, 'juba', .044, .0145, .1, .03, 4, seed=8, sobe=.10, var=.1), 'Head')
for sg in (1, -1):
    c.poe(trancas([(sg*.066, f.y-.085, f.z+.066), (sg*.088, f.y-.17, f.z+.100), (sg*.096, f.y-.26, f.z+.118), (sg*.098, f.y-.335, f.z+.112)], .027, 'tranca' if mat('tranca', 0x5a5e6c, 0x16181f, 0xb0c0d0, .8, .7, 12, 'pelo') else '', 7), wr)
    for d in (0, 1): c.poe(torno('an', [(.024, -.012), (.035, -.009), (.035, .009), (.024, .012)], 'aco', 14, (sg*(.0895+.006*d), f.y-.185-.115*d, f.z+.104+.012*d), eixo=(-sg*.12, 1, -.18)), wr)
    c.poe(mechas('pt', [(V((sg*.098, f.y-.325, f.z+.112)), (sg*.12*k, -1, .05*k), (sg*.3, 0, 1), 1) for k in (-1, 0, 1)], 'barba', .075, .020, .0, .1, 4, seed=3), wr)
# cinto largo com fivela redonda de aço, ganchos, argola e a bolsa listrada
c.cinto('couro', None, y+.070, 1.0, .174, .078); c.v(c.loft([(y+.106, .174, .148, 0, -.006), (y+.110, .184, .156, 0, -.006), (y+.120, .184, .156, 0, -.006), (y+.124, .174, .148, 0, -.006)], 'aco', 26, esp=.010)); c.v(c.loft([(y+.018, .176, .150, 0, -.006), (y+.022, .186, .158, 0, -.006), (y+.032, .186, .158, 0, -.006), (y+.036, .176, .150, 0, -.006)], 'aco', 26, esp=.010))
W1 = lambda p: {'Hips': 1}; M = TM((0, y+.070, .166), x=90); c.poe(poe(torno('fiv', [(0, .012), (.030, .012), (.036, .020), (.052, .020), (.062, .008), (.062, -.008)], 'aco', 20), M), W1); c.poe(poe(torno('fv0', [(0, .018), (.030, .016), (.031, .010)], 'ferro', 16), M), W1); P = []
for i in range(16): t = i/15; an = 2*PI*1.6*t; P.append((math.cos(an)*.023*(1-.8*t), y+.070+math.sin(an)*.023*(1-.8*t), .186, .0040))
c.poe(tubo('fve', P, 'runa', 4), W1)
for sg in (1, -1):
    for x in (.098, .150): M = TM((sg*x, y+.070, .156-x*x*3.3), y=sg*x*330); c.poe(poe(torno('tac', [(0, .016), (.012, .014), (.017, .004), (.017, -.004)], 'aco', 10), M@TM(x=90)), W1)
c.poe(tubo('arg', [(.135+math.cos(a)*.030, y-.012+math.sin(a)*.040, .156-math.cos(a)*.016, .0090) for a in [2*PI*i/18 for i in range(19)]], 'corr', 6), W1); c.poe(tubo('gan', [(.166, y+.020, .125, .010), (.180, y-.025, .135, .011), (.186, y-.085, .135, .011), (.162, y-.110, .145, .010), (.140, y-.085, .150, .003)], 'aco', 6, 14), W1)
c.poe(carne('bls', [((-.165, y+.015, .085), .046, (-.178, y-.045, .075), .058, (1, 1, .9))], 'pelo0', .012, 3, 320), W1); [c.poe(tubo('lst', [(-.172+math.cos(a)*(.039+.005*i), y+.000-.034*i+.012*math.sin(a), .080+math.sin(a)*(.036+.005*i), .0085) for a in [2*PI*j/16 for j in range(17)]], 'couro', 5), W1) for i in range(3)]
# avental de couro com barra costurada e espiral; placas de couro e azul nas coxas
wa = lambda p: {'Hips': .60, 'LeftUpperLeg': .20, 'RightUpperLeg': .20}; av = lambda a, b: ((a-.5)*(.185+.045*b), y+.020-.42*b, .170+.030*b+.012*math.cos((a-.5)*11)*b)
o = pano('ave', av, 12, 11, 'avental', .014, .14, 9); pinta(o, lambda p, n: (0x2c120c, .55*sm(y-.18, y-.42, p.y))); c.poe(o, wa)
for a in (.035, .965): c.poe(tubo('avb', [(*(V(av(a, i/10*.86))+V((0, 0, .009))), .0075) for i in range(11)], 'couro2', 5), wa)
P = []
for i in range(26): t = i/25; an = 1.6*2*PI*t; p = V(av(.5+math.cos(an)*.27*(1-.86*t), .40+math.sin(an)*.125*(1-.86*t))); P.append((p.x, p.y, p.z+.0095, .0070*(1-.4*t)))
c.poe(tubo('ave_', P, 'tinta', 4, None, .5), wa)
for k in range(3): p = V(av(.5, .60+.075*k)); c.poe(prisma('los', [(0, .016-.002*k), (.014-.002*k, 0), (0, -.016+.002*k), (-.014+.002*k, 0)], .006, 'tinta', TM((p.x, p.y, p.z+.009)), 0), wa)
wl = lambda p: {'LeftUpperLeg': .82, 'Hips': .18}
def aba(m, dx, y0, comp, r, esp_, larg, fr=None):   # placa que acompanha a coxa por fora
    g = lambda x, yy, z: (c.UL.x+.016+math.sin(x/r+dx)*(r+yy*.13+z), y0+yy, c.UL.z+.006+math.cos(x/r+dx)*(r+yy*.13+z)); pol = [(-larg, 0), (larg, .012), (larg*1.10, -comp*.62), (larg*.25, -comp), (-larg*.95, -comp*.70)]; c.par(prisma('aba', pol, esp_, m, None, .005, curva=g), wl)
    if fr: q = pol+[pol[0]]; c.par(tubo('abf', [(*g(*a, esp_*.55), .0068) for i in range(5) for a in [tuple(q[i][j]+(q[i+1][j]-q[i][j])*t/3 for j in (0, 1)) for t in range(3)]]+[(*g(*pol[0], esp_*.55), .0068)], fr, 5), wl)
aba('couro', .95, .965, .290, .108, .016, .080, 'aco'); aba('azul', .95, .935, .185, .119, .012, .050, 'tinta')
# calça (as pernas do corpo do herói), caneleiras de ferro, correntes e botas largas com biqueira de aço
o = H.malha('Corpo', 'calca', lambda p, d: .20 < p.y < 1.07 and abs(p.x) < .25 and 'Hand' not in d, True, lambda p, n, w: p+n*(.014+.006*math.sin(p.y*70+p.x*50)), .55); pinta(o, lambda p, n: (0x0c1228, .6*sm(.62, .5, p.y)))
def bota(m, tr, b): pass
c.sapato = bota; c.greva('ferro', 'aco', 1.14); del c.sapato; c.joelheira('ferro', None, 1.16, .01); x, fo, to = c.FO.x+.007, c.FO, c.TO
c.par(carne('bot', [((x, .075, fo.z-.004), .062, (x, .160, fo.z+.004), .060), ((x, .046, fo.z-.012), .054, (x+.004, .046, fo.z+.10), .056, (1.06, .85, 1)), ((x+.004, .048, fo.z+.10), .056, (x+.006, .040, to.z+.040), .050, (1.18, .84, 1))], 'bota', .0115, 3, 620), c.wb); c.par(carne('biq', [((x+.005, .044, to.z+.030), .055, (x+.006, .036, to.z+.052), .049, (1.22, .84, 1))], 'ferro', .0115, 2, 260), 'LeftToes')
c.par(prisma('sol', [(-.052, -.075), (.052, -.075), (.056, .02), (.070, .13), (.052, .205), (0, .222), (-.046, .205), (-.062, .13), (-.052, .02)], .022, 'couro2', TM((x+.003, .010, fo.z))@Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 0, 0, 1))), .005), c.wb)
for z in (.045, .085): c.par(tubo('tb', [(x+math.sin(a)*.060, .046+math.cos(a)*.056, fo.z+z, .0085) for a in [math.radians(-95+190*i/10) for i in range(11)]], 'couro', 5), 'LeftFoot')
P = [(V((x+math.sin(a)*.056, .195, fo.z+.004+math.cos(a)*.058)), (math.sin(a)*.65, -.8, math.cos(a)*.65), (math.sin(a), .2, math.cos(a))) for a in [2*PI*i/18 for i in range(18)]]; c.par(mechas('pbt', P, 'pelo', .085, .023, .2, .15, 4, seed=9, sobe=.10), 'LeftLowerLeg')
for i in range(2): t = .235+.030*i; c.par(tubo('cor', [(x+.001+math.sin(a)*(.080+.004*(i % 2)), t+.014*math.sin(a*2+i*2), fo.z+.002+math.cos(a)*(.082+.004*(i % 2)), .0115) for a in [2*PI*j/30 for j in range(31)]], 'corr', 5, None, aneis=.34), 'LeftLowerLeg')
# medidas do Nicolau
LA2, HA2 = V((.895, 1.60, -.055)), V((1.255, 1.60, -.05))
molda(c, {'Hips': (0, .975, -.03), 'Spine': (0, 1.115, -.01), 'Chest': (0, 1.255, 0), 'UpperChest': (0, 1.43, .02), 'Neck': (0, 1.665, .055), 'Head': (0, 1.735, .12), 'LeftShoulder': (.075, 1.64, .02), 'LeftUpperArm': (.475, 1.60, -.05), 'LeftLowerArm': tuple(LA2), 'LeftHand': tuple(HA2), 'LeftUpperLeg': (.235, .965, -.035), 'LeftLowerLeg': (.235, .505, -.035), 'LeftFoot': (.235, .118, -.10), 'LeftToes': (.235, .022, .115)},
    {'*': (2.05, 1.25, 2.2), 'Hips': (2.02, 1.16, 2.15), 'Spine': (2.05, 1.35, 2.3), 'Chest': (2.05, 1.33, 2.3), 'UpperChest': (2.05, 1.22, 2.15), 'Neck': (1.6, 1.15, 1.6), 'Head': (1.42, 1.33, 1.42), 'LeftShoulder': (2.0, 1.45, 2.05), 'LeftUpperArm': (1.68, 2.15, 2.2), 'LeftLowerArm': (1.48, 2.55, 2.5), 'LeftHand': (1.72, 2.1, 2.0), 'LeftUpperLeg': (1.95, 1.07, 1.95), 'LeftLowerLeg': (1.72, .85, 1.7), 'LeftFoot': (1.95, 1.36, 1.75), 'LeftToes': (1.95, 1.4, 1.75)})
alisa(corpo, lambda p: max(math.exp(-((abs(p.x)-LA2.x)/.10)**2), .8*math.exp(-((abs(p.x)-HA2.x)/.05)**2)) if p.y > 1.2 else 0, 5)
if __name__ == '__main__': C.fecha(extra=dict(alt=2.2))
