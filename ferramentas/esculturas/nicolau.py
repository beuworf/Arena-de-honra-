# Nicolau Andarilho (F7) no corpo padrão do jogo, com as proporções do modelo antigo (2,2 m, tronco de barril, braços e mãos enormes, pernas curtas).
# Tudo é esculpido no tamanho do herói e a função molda() leva para as medidas dele. python3 nicolau.py -> modelos/chefe_nicolau.json
import sys, os; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
from heroi import *
C = c = Hum('nicolau', 'homem'); H = Heroi(c); pel = H.img('Corpo', .85); rd = random.Random(7)
mat('pele', 0, 0x6a5a62, None, img=pel, tom=0xdcc6ba, var=.06, rug=.15); mat('gelo', 0x4fb4f0, 0x1a4c9c, 0xe8fbff, 1, .7, 8, 'martelado', met=.35, var=.35, glow=(0x8fe4ff, 7, .07)); mat('gelo2', 0x86d4ff, 0x2a6ac0, 0xffffff, 1, .4, 7, 'martelado', met=.4); mat('neve', 0xcfe6f4, 0x6a90b8, 0xffffff, .4, .5, 9, img=pel, tom=0xb8dcf2, var=.1)
mat('juba', 0x7d7c80, 0x2a2830, 0xdcdce2, .6, 1, 12, 'pelo', var=.2); mat('barba', 0x908e90, 0x34323a, 0xeceaee, .6, 1, 12, 'pelo', var=.2); mat('ferro', 0x7f96b4, 0x1e2838, 0xe8f2ff, 1, .5, 8, 'martelado', met=.6, mancha=(0x4e5e76, .5, 5)); mat('aco', 0x9aa6b8, 0x2a303c, 0xffffff, 1, .4, 8, 'martelado', met=.7); mat('tinta', 0xdfeaf6, 0x8298b4, None, rug=.3)
mat('couro', 0x6a4530, 0x1e100a, 0xb88a60, .8, .6, 9); mat('couro2', 0x4a3830, 0x181010, 0x9a7c6c, .8, .6, 9); mat('avental', 0x6a4c3c, 0x261812, 0xa07c64, .5, .8, 8, 'pano'); mat('calca', 0x4a5670, 0x161a28, 0x8494b4, .4, .8, 9, 'pano', var=.2); mat('azul', 0x2f62b4, 0x0e1c48, 0x8cb4f0, .8, .5, 9)
mat('osso', 0xe2dac4, 0x564a3c, 0xffffff, .9, .35, 9, mancha=(0x8a7a5c, .5, 5)); mat('corr', 0x5c6478, 0x14161e, 0xb8c4dc, 1, .4); mat('bota', 0x4a3a30, 0x14100c, 0x94785c, .8, .6, 9); mat('branco', 0xe8eef4, 0x8a98b0, None, rug=.05, var=0); mat('olho', 0x8fe4ff, brilho=1); mat('preto', 0x14161c, 0x060608, None)
u, l, h, hd, yc, y = c.UA, c.LA, c.HA, c.HD, c.UC.y, c.HI.y; k = 1
# corpo do herói: rosto, pescoço, braços e mãos fechadas em garra de agarrar; o braço esquerdo vira gelo do cotovelo para baixo
gar = H.dedos((26, 38, 26), (8, 16, 14), 3)
serra = lambda p: .030*math.sin(math.atan2(p.y-u.y, p.z-u.z)*4)+.016*math.sin(math.atan2(p.y-u.y, p.z-u.z)*9+1)
def pm(p, d): return 'gelo' if p.x > l.x+.005+serra(p) and p.y > 1.2 else 'neve' if p.x > l.x-.055+serra(p)*1.3 and p.y > 1.2 else 'couro2' if abs(p.x) < .205 and p.y < 1.545 else 'pele'   # camisa de couro por baixo do colete
corpo = H.malha('Corpo', pm, lambda p, d: 'Leg' not in d and 'Foot' not in d and 'Toe' not in d and (p.y > 1.42 or abs(p.x) > .17), True, lambda p, n, w: gar(p, n, w)-n*(.016*sm(.15, .19, abs(p.x))*(1-sm(.25, .31, abs(p.x)))), .6); H.alvo(corpo)
H.malha('Eyes', 'branco', red=.3)
for sg in (1, -1): c.poe(esfera('iris', (sg*.0325, 1.6995, .0795), .0085, 'olho', (1, 1, .45)), 'Head')
# lascas de gelo que crescem no antebraço, no cotovelo e nos nós dos dedos
def cristal(p, d, comp, r, m, w, n=5):
    p, d = V(p), V(d).normalized(); o = tubo('cr', [(*(p-d*r*.6), r*.85), (*(p+d*comp*.2), r), (*(p+d*comp*.6), r*.72), (*(p+d*comp), .001)], m, n, None, .7)
    for g in o.data.polygons: g.use_smooth = False
    c.poe(o, w)
for x, a, q, r in ((.03, 150, .15, .030), (.07, 120, .13, .026), (.10, 165, .11, .024), (.05, 200, .10, .022), (.14, 140, .09, .019), (.17, 110, .07, .015), (.02, 95, .09, .020)): a = math.radians(a); cristal((l.x+x, l.y+math.sin(a)*.035, l.z+math.cos(a)*.035), (-.45, math.sin(a)+.15, math.cos(a)), q, r, 'gelo2' if x*100 % 2 < 1 else 'gelo', 'LeftLowerArm')
for z in (.036, .012, -.012, -.034): cristal((h.x+.098, h.y+.012, h.z+z), (.35, 1, 0), .045, .013, 'gelo2', 'LeftHand', 4)
for i in range(9): a = rd.uniform(0, 2*PI); cristal((l.x-.045+rd.uniform(-.02, .02), l.y+math.sin(a)*.048, l.z+math.cos(a)*.046), (-1, math.sin(a)*.5, math.cos(a)*.5), .05, .012, 'gelo2', ['LeftUpperArm', 'LeftLowerArm'], 4)
# colete de couro (barriga de barril), costuras e tiras nas costas
S = [(y+.075, .150, .128, 0, -.006), (y+.13, .160, .142, 0, .004), (c.CH.y-.01, .166, .148, 0, .006), (c.CH.y+.07, .172, .142, 0, .0), (yc+.01, .182, .134, 0, -.012), (yc+.08, .176, .122, 0, -.022), (yc+.14, .150, .112, 0, -.03), (yc+.185, .118, .098, 0, -.036), (yc+.225, .092, .086, 0, -.030)]
c.v(c.loft([tuple(q) for q in suave(S, 14)], 'couro2', 28, esp=.012, rel=lambda a, y_: -.007*math.exp(-(math.sin(a)/.05)**2)+.004*math.cos(a*2))); c.v(c.friso(0, 'couro', .010)); c.v(c.friso(-1, 'couro', .012))
for sg in (1, -1):
    c.v(tubo('cost', [(sg*.085, y+.09, .118, .008), (sg*.095, c.CH.y+.0, .134, .008), (sg*.092, yc-.02, .122, .008), (sg*.085, yc+.05, .098, .008)], 'couro', 5, 9))
    c.v(prisma('sus', [(-.016, .16), (.016, .16), (.020, -.20), (-.020, -.20)], .012, 'couro', None, .003, curva=lambda x, y_, z, sg=sg: (sg*(.05+.18*max(0, y_)*1.0)+x, yc-.02+y_, -.150+z+.18*max(0, y_)**1.4*2-.05*max(0, -y_-.1))))
c.v(carne('bol', [((-.045, y+.085, -.150), .042, (.045, y+.085, -.150), .042, (1, 1.05, .7)), ((0, y+.115, -.160), .034)], 'couro', .012, 3, 320)); c.v(tubo('bolt', [(-.075, y+.12, -.150, .008), (0, y+.085, -.196, .009), (.075, y+.12, -.150, .008)], 'couro2', 5, 8))
# faixa larga de couro sobre o peito, gola de aço em bico e a caveira de carneiro
c.v(c.loft([(yc-.030, .182, .138, 0, -.006), (yc-.025, .191, .147, 0, -.006), (yc+.040, .196, .146, 0, -.012), (yc+.046, .186, .136, 0, -.012)], 'couro', 28, esp=.012)); c.v(c.friso(0, 'couro2', .008)); c.v(c.friso(-1, 'couro2', .008))
for sg in (1, -1):
    c.v(prisma('gb', [(0, .050), (sg*.040, .072), (sg*.120, .030), (sg*.128, -.004), (sg*.050, -.028), (0, -.062)][::sg], .030, 'aco', TM((0, yc+.018, .164), x=-6), .006, curva=lambda x, y_, z: (x, y_, z-abs(x)**1.5*1.0)))
    for i in range(2): c.v(esfera('pin', (sg*(.150+.028*i), yc+.006-.020*i, .118-.030*i), .015-.002*i, 'aco', (1, 1.2, 1)))
c.v(prisma('gc', [(-.030, .064), (.030, .064), (.052, .020), (.026, -.050), (0, -.078), (-.026, -.050), (-.052, .020)], .036, 'ferro', TM((0, yc+.024, .176), x=-6), .008)); c.v(prisma('gd', [(-.014, .034), (.014, .034), (.022, .010), (0, -.040), (-.022, .010)], .046, 'aco', TM((0, yc+.024, .178), x=-6), .006))
M = TM((0, yc-.185, .160), x=6, e=.185); cr = carne('cav', [((0, .72, 0), .30, (0, .52, .02), .26, (1, 1, .55)), ((0, .50, .03), .22, (0, -.02, .06), .13, (1, 1, .62)), ((.20, .66, .02), .12, (.24, .52, .02), .08, 's'), ((.05, -.05, .06), .08, (.05, -.16, .05), .05, 's')], 'osso', .035, 3, 520); c.poe(poe(cr, M), lambda p: {'Chest': .6, 'UpperChest': .4})
for sg in (1, -1): c.poe(poe(esfera('orb', (sg*.155, .56, .17), .072, 'preto', (.9, 1.2, .5)), M), lambda p: {'Chest': .6, 'UpperChest': .4}); c.poe(poe(tubo('nar', [(sg*.045, .12, .155, .028), (sg*.03, -.02, .15, .012)], 'preto', 5), M), lambda p: {'Chest': .6, 'UpperChest': .4}); c.poe(poe(tubo('ccv', [(sg*.22, .84, 0, .11), (sg*.46, .98, .0, .105), (sg*.70, .90, .04, .085), (sg*.80, .66, .10, .06), (sg*.72, .48, .16, .004)], 'osso', 7, 13, aneis=.06), M), lambda p: {'Chest': .6, 'UpperChest': .4})
c.v(tubo('ct', [(-.10, yc-.01, .148, .007), (-.05, yc-.055, .160, .007), (0, yc-.070, .166, .007), (.05, yc-.055, .160, .007), (.10, yc-.01, .148, .007)], 'corr', 5, 12, aneis=.25))
# ombreiras de ferro: placas grandes que sobem em volta do pescoço, com espirais brancas; pelo claro embaixo
def placa(a, b, kx=1):
    """a 0..1 = da frente para trás; b 0..1 = da gola para o ombro"""
    t = -1.15+2.3*a; x = .072+.200*math.sin(b*PI/2)+.030*math.cos(t)*b; yy = u.y+.135+.075*(1-b)**3*(1-.5*t*t)-.150*b**2.6-.050*abs(t)**2.6*(.5+.5*b); z = -.018+math.sin(-t)*(.140+.045*b); return (x, yy, z)
WO = lambda p: {'LeftShoulder': .8, 'UpperChest': .2}
o = pano('omb', placa, 14, 8, 'ferro', .024); 
for g in o.data.polygons: g.use_smooth = False
c.par(o, WO)
for q in ([placa(i/14, 0) for i in range(15)], [placa(i/14, 1) for i in range(15)], [placa(0, i/8) for i in range(9)], [placa(1, i/8) for i in range(9)]): c.par(tubo('omf', [(*p, .0125) for p in q], 'aco', 5), WO)
def esp_(a0, b0, r, volta, sg, larg=.0085):   # espiral pintada na placa
    P = []
    for i in range(20): t = i/19; an = sg*volta*2*PI*t; R = r*(1-.86*t); a_1, b_1 = a0+math.cos(an)*R*.62, b0+math.sin(an)*R; p = V(placa(a_1, b_1)); e = .002; du = V(placa(a_1+e, b_1))-p; dv = V(placa(a_1, b_1+e))-p; n_ = du.cross(dv).normalized(); n_ = n_ if n_.y > 0 else -n_; P.append((*(p+n_*.0135), larg*(1-.5*t)))
    c.par(tubo('esp', P, 'tinta', 4, None, .5), WO)
esp_(.27, .42, .27, 1.35, 1); esp_(.74, .45, .25, 1.3, -1)
P = []
for i in range(54): a = rd.uniform(.02, .98); p = V(placa(a, 1)); P.append((p+V((-.016, -.006, 0)), (.75, -1.1, (p.z+.018)*3)))
c.par(pelos('pel', P, mat('pele_a', 0xb4c0d4, 0x4c5a78, 0xf4f8ff, .5, .9, 9, 'pelo') and 'pele_a', .085, .021, seed=3, n=3), lambda p: {'LeftShoulder': .8, 'UpperChest': .2})
# cabeça: juba e barba de carvão enormes, duas pontas com anéis de aço
H.malha('Eyebrows', 'juba', move=lambda p, n, w: p+V((0, .001, .004))+n*.005, red=.35); H.malha('Hair_Beard', 'barba', move=lambda p, n, w: p+n*.007, red=.6); c.fc = c.HD+V((0, .105, .012)); f = c.fc
c.poe(carne('jub', [((0, 1.765, -.035), .092, (0, 1.72, -.055), .100, (1, .92, 1.06)), ((.070, 1.69, -.040), .046, (.078, 1.60, -.030), .048, 's'), ((0, 1.62, -.085), .095, (0, 1.53, -.100), .085, (1.25, 1, .8))], 'juba', .014, 3, 900, .010), lambda p: {'Head': sm(1.47, 1.62, p.y), 'UpperChest': 1-sm(1.47, 1.62, p.y)}); P = []
for i in range(118):
    a = rd.uniform(-2.35, 2.35)+PI; v = rd.random(); yy = 1.835-.33*v; r = .060+.062*math.sin(min(1, v*2.2+.15)*PI/2)+.018*v; p = V((math.sin(a)*r, yy, math.cos(a)*r*1.08-.030-.035*v)); P.append((p, (math.sin(a)*.62, .50-1.75*v, math.cos(a)*.7-.75)))
for i in range(26): a = rd.uniform(-1.0, 1.0); P.append((V((math.sin(a)*.082, 1.800-.030*abs(a), .052*math.cos(a)+.006)), (math.sin(a)*.5, 1.0, -.9)))
c.poe(pelos('juba', P, 'juba', .088, .025, seed=11, jit=.3, n=3), lambda p: {'Head': sm(1.47, 1.62, p.y), 'UpperChest': 1-sm(1.47, 1.62, p.y)})
wr = lambda p: {'Head': .35+.65*sm(1.44, 1.62, p.y), 'UpperChest': .65*(1-sm(1.44, 1.62, p.y))}
c.barba('barba', .27, .115, 1.12, seed=4, n=62, big=False)
for sg in (1, -1):
    c.poe(tubo('bg', [(sg*.004, f.y-.034, f.z+.096, .012), (sg*.034, f.y-.043, f.z+.090, .018), (sg*.066, f.y-.080, f.z+.074, .017), (sg*.088, f.y-.140, f.z+.074, .013), (sg*.094, f.y-.185, f.z+.082, .002)], 'barba', 6, 11), 'Head')
    c.poe(tubo('tr', [(sg*.050, f.y-.10, f.z+.066, .026), (sg*.078, f.y-.17, f.z+.092, .030), (sg*.088, f.y-.235, f.z+.110, .026), (sg*.094, f.y-.29, f.z+.112, .030), (sg*.096, f.y-.37, f.z+.100, .002)], 'barba', 8, 16, aneis=.08), wr)
    for d in (0, 1): c.poe(torno('an', [(.027, -.010), (.036, -.008), (.036, .008), (.027, .010)], 'aco', 12, (sg*(.0865+.004*d), f.y-.222-.026*d, f.z+.109), eixo=(-sg*.12, 1, -.18)), wr)
# cinto largo com ferragens, ganchos, argola e a bolsa listrada
c.cinto('couro', None, y+.070, 1.0, .172, .070); c.v(c.loft([(y+.108, .172, .146, 0, -.006), (y+.112, .182, .154, 0, -.006), (y+.130, .182, .154, 0, -.006), (y+.134, .172, .146, 0, -.006)], 'corr', 26, esp=.010)); c.v(c.loft([(y+.030, .176, .150, 0, -.006), (y+.034, .186, .158, 0, -.006), (y+.050, .186, .158, 0, -.006), (y+.054, .176, .150, 0, -.006)], 'corr', 26, esp=.010))
ws = {'Hips': 1}; W1 = lambda p: ws
for sg in (1, -1):
    for x in (.070, .112): c.poe(prisma('fv', [(-.011, .062), (.011, .062), (.013, -.058), (-.013, -.058)], .018, 'aco', TM((sg*x, y+.082, .160-x*x*2.6), y=sg*x*300), .004), W1)
c.poe(tubo('arg', [(.135+math.cos(a)*.036, y+.030+math.sin(a)*.036, .150-math.cos(a)*.022, .0085) for a in [2*PI*i/16 for i in range(17)]], 'aco', 6), W1); c.poe(tubo('gan', [(.150, y+.075, .125, .010), (.165, y+.030, .140, .010), (.172, y-.030, .140, .010), (.150, y-.055, .150, .009), (.128, y-.035, .155, .003)], 'corr', 6, 12), W1)
c.poe(carne('bls', [((-.160, y+.030, .080), .044, (-.172, y-.020, .070), .052, (1, 1, .9))], 'pele_a', .012, 3, 260), W1); [c.poe(tubo('lst', [(-.166+math.cos(a)*.052, y+.012-.030*i+.012*math.sin(a), .076+math.sin(a)*.050, .0055) for a in [2*PI*j/14 for j in range(15)]], 'couro', 4), W1) for i in range(2)]
# avental de couro rasgado na frente, abas de couro e azul nas coxas
wa = {'Hips': .60, 'LeftUpperLeg': .20, 'RightUpperLeg': .20}; c.poe(pano('ave', lambda a, b: ((a-.5)*(.170+.035*b), y+.060-.44*b, .168+.030*b+.010*math.cos((a-.5)*11)*b), 8, 9, 'avental', .012, .20, 9), lambda p: wa); c.poe(tubo('avb', [((a-.5)*.170, y+.045, .172, .008) for a in [i/8 for i in range(9)]], 'couro2', 5), lambda p: wa)
wl = lambda p: {'LeftUpperLeg': .75, 'Hips': .25} if p.y > .75 else {'LeftUpperLeg': .8, 'LeftLowerLeg': .2}
def aba(m, dx, y0, comp, r, esp, larg):   # placa pendurada na coxa, por fora
    return prisma('aba', [(-larg, 0), (larg, .01), (larg*1.08, -comp*.66), (larg*.2, -comp), (-larg*.85, -comp*.80)], esp, m, None, .005, curva=lambda x, yy, z: (c.UL.x+.014+math.sin(x/r+dx)*(r+z), y0+yy, c.UL.z+.004+math.cos(x/r+dx)*(r+z)))
c.par(aba('couro', .72, .735, .215, .100, .014, .068), wl); c.par(aba('azul', .72, .725, .165, .116, .010, .046), wl); c.par(aba('couro', .72, .700, .090, .126, .010, .024), wl); c.par(aba('azul', 1.25, .90, .17, .098, .010, .052), lambda p: {'LeftUpperLeg': .55, 'Hips': .45})
# calça (as pernas do corpo do herói), caneleiras de ferro, correntes e botas
H.malha('Corpo', 'calca', lambda p, d: .20 < p.y < 1.07 and abs(p.x) < .25 and 'Hand' not in d, True, lambda p, n, w: p+n*(.014+.005*math.sin(p.y*70+p.x*50)), .5)
c.greva('ferro', 'aco', 1.12, 'bota'); c.P = [q for q in c.P if not q[0].name.startswith('tx')]; c.joelheira('ferro', None, 1.10, .0)
for i in range(3): t = .22+.022*i; c.par(tubo('cor', [(c.FO.x+.008+math.sin(a)*(.078+.004*(i % 2)), t+.012*math.sin(a*2+i*2), c.FO.z+.002+math.cos(a)*(.080+.004*(i % 2)), .0105) for a in [2*PI*j/26 for j in range(27)]], 'corr', 5, None, aneis=.32), 'LeftLowerLeg')
c.par(c.loft([(.128, .070, .076, c.FO.x+.007, c.FO.z+.004), (.134, .078, .084, c.FO.x+.007, c.FO.z+.004), (.160, .076, .080, c.FO.x+.007, c.FO.z), (.166, .066, .070, c.FO.x+.007, c.FO.z)], 'couro', 14, esp=.010), 'LeftLowerLeg')
# medidas do Nicolau
molda(c, {'Hips': (0, .975, -.03), 'Spine': (0, 1.115, -.01), 'Chest': (0, 1.255, 0), 'UpperChest': (0, 1.43, .02), 'Neck': (0, 1.665, .055), 'Head': (0, 1.735, .12), 'LeftShoulder': (.075, 1.64, .02), 'LeftUpperArm': (.475, 1.60, -.05), 'LeftLowerArm': (.895, 1.60, -.055), 'LeftHand': (1.255, 1.60, -.05), 'LeftUpperLeg': (.235, .965, -.035), 'LeftLowerLeg': (.235, .505, -.035), 'LeftFoot': (.235, .118, -.10), 'LeftToes': (.235, .022, .115)},
    {'*': (2.05, 1.25, 2.2), 'Hips': (2.02, 1.16, 2.15), 'Spine': (2.05, 1.35, 2.3), 'Chest': (2.05, 1.33, 2.3), 'UpperChest': (2.05, 1.22, 2.15), 'Neck': (1.6, 1.15, 1.6), 'Head': (1.42, 1.33, 1.42), 'LeftShoulder': (2.0, 1.45, 2.05), 'LeftUpperArm': (1.68, 2.15, 2.2), 'LeftLowerArm': (1.48, 2.55, 2.5), 'LeftHand': (1.72, 2.1, 2.0), 'LeftUpperLeg': (1.95, 1.07, 1.95), 'LeftLowerLeg': (1.72, .85, 1.7), 'LeftFoot': (1.95, 1.36, 1.75), 'LeftToes': (1.95, 1.4, 1.75)})
if __name__ == '__main__': C.fecha(extra=dict(alt=2.2))
