# Jack Geisel, forma de homem-urso (F6u): o corpo padrão do jogo com as medidas do urso antigo (2,3 m curvado, tronco enorme, braços até o chão),
# a mesma roupa, runas e cristais do jack.py, cabeça de urso e pelagem. python3 fera.py -> modelos/chefe_fera.json; depois python3 urso.py refaz as animações.
import sys, os, runpy; A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, '..', 'combate')]
globals().update({k: v for k, v in runpy.run_path(os.path.join(A, 'jack.py'), init_globals=dict(FERA=1)).items() if not k.startswith('__')})
rd = random.Random(12); mat('cara', 0xe6dcd6, 0x7c6c74, 0xffffff, .7, .8, 9, 'pelo', var=.12, mancha=(0xa49a9e, .5, 5)); mat('foc', 0xc0a49c, 0x5c464a, 0xf4e4dc, .7, .6, 9, var=.1); mat('nariz', 0x2a2830, 0x08080c, 0x9094a8, 1, .3); mat('boca', 0x5a2430, 0x20080e, None, rug=.2); mat('dente', 0xf4ecd8, 0x8c7c64, 0xffffff, .8, .2); mat('orelha', 0x8c7078, 0x40303a, None, rug=.3)
# ---- cabeça: crânio largo, focinho curto, boca entreaberta com presas (espaço do herói; o molda() aumenta depois)
Y = 1.715; hw = lambda p: {'Head': sm(1.48, 1.62, p.y), 'UpperChest': 1-sm(1.48, 1.62, p.y)}
c.poe(carne('cab', [((0, Y+.045, -.020), .098, (0, Y+.010, -.045), .104, (1.08, .95, 1)), ((.034, Y+.062, .045), .042, (.052, Y+.030, .040), .050, 's'), ((.076, Y-.030, .005), .056, (.066, Y-.075, .010), .052, 's'), ((0, 1.62, -.050), .092, (0, 1.53, -.060), .100, (1.25, 1, 1)), ((0, Y+.005, .060), .056, (0, Y-.010, .100), .047, (1.05, .95, 1))], 'cara', .011, 3, 1500, .007), hw)
c.poe(carne('foc', [((0, Y-.012, .085), .047, (0, Y-.020, .150), .037, (1.12, .86, 1)), ((.020, Y-.036, .120), .024, (.017, Y-.036, .156), .021, 's')], 'foc', .008, 3, 560), 'Head')
c.poe(carne('man', [((0, Y-.088, .040), .045, (0, Y-.092, .128), .025, (1.1, .75, 1))], 'foc', .008, 3, 300), 'Head'); c.poe(esfera('bo', (0, Y-.066, .092), .040, 'boca', (1.0, .52, 1.15)), 'Head')
c.poe(carne('nar', [((.010, Y+.004, .184), .0165, (-.010, Y+.004, .184), .0165), ((0, Y-.010, .184), .012)], 'nariz', .006, 2, 160), 'Head')
for sg in (1, -1):
    for x, y0, z, k in ((.024, Y-.046, .160, -.034), (.031, Y-.046, .128, -.018), (.012, Y-.048, .172, -.013)): c.poe(tubo('de', [(sg*x, y0+.006, z, .0075), (sg*x, y0+k*.5, z+.002, .0058), (sg*x*.98, y0+k, z-.002, .0008)], 'dente', 5), 'Head')
    c.poe(tubo('df', [(sg*.021, Y-.084, .140, .0068), (sg*.022, Y-.066, .144, .0050), (sg*.022, Y-.050, .143, .0008)], 'dente', 5), 'Head')
    c.poe(carne('or', [((sg*.088, Y+.105, -.030), .036, (sg*.100, Y+.128, -.034), .034, (1, 1, .55))], 'cara', .008, 2, 220), 'Head'); c.poe(esfera('ori', (sg*.099, Y+.124, -.014), .023, 'orelha', (1, 1.1, .35)), 'Head')
# olho aceso, sobrancelhas fechadas e tapa-olho assentados na superfície do crânio
cab = next(o for o, _ in c.P if o.name.startswith('cab')); H.alvo(cab); zf = lambda x, y: H.cola(V((x, y, .5)), V((x, y, -.1)))[0].z
def no(x, y, f=0): return V((x, y, zf(x, y)+f))
q = no(.046, Y+.030); c.poe(esfera('olh', q-V((0, 0, .004)), .0215, 'preto', (1.2, .82, .62)), 'Head'); c.poe(esfera('iri', q+V((-.001, 0, .0045)), .0150, 'runa', (1.12, .80, .55)), 'Head')
for sg in (1, -1): c.poe(tubo('sob', [(*no(sg*.012, Y+.036, .008), .010), (*no(sg*.034, Y+.050, .011), .0155), (*no(sg*.058, Y+.066, .008), .0140), (*no(sg*.078, Y+.076, .002), .005)], 'pelo', 7, 9), 'Head')
c.poe(prisma('tap', [(-.030, .022), (.026, .024), (.031, .002), (.012, -.030), (-.012, -.030), (-.030, -.004)], .010, 'preto', None, .003, curva=lambda x, y, z: (-.047+x, Y+.030+y, zf(max(-.074, min(-.020, -.047+x)), Y+.030+y)+.012+z)), 'Head')
def tira(a0, a1, y0, y1, n=20):
    P = []
    for i in range(n+1): a = math.radians(a0+(a1-a0)*i/n); y_ = y0+(y1-y0)*i/n; q, _ = H.cola(V((math.sin(a)*.3, y_, math.cos(a)*.3)), V((0, y_, -.01))); q and P.append((*(q+V((math.sin(a), 0, math.cos(a)))*.005), .0085))
    len(P) > 1 and c.poe(tubo('tira', P, 'preto', 5, ach=.45), 'Head')
tira(-16, 118, Y+.050, Y+.098); tira(-38, -118, Y+.034, Y+.040)
# juba branca: coroa penteada para trás, bochechas, barba em duas pontas amarradas e tranças (marcas do Jack)
P = []
for i in range(78):
    a = rd.uniform(-2.0, 2.0)+PI; v = rd.random(); r_ = .070+.055*math.sin(min(1, v*2)*PI/2); P.append((V((math.sin(a)*r_*1.08, Y+.135-.27*v, math.cos(a)*r_-.030)), (math.sin(a)*.8, .35-1.3*v, math.cos(a)*.6-.8)))
for sg in (1, -1):
    for i in range(24): v = rd.random(); P.append((V((sg*(.098-.024*v), Y+.030-.13*v, -.005+.035*v)), (sg*.9, -.8-.5*v, -.10+.25*v)))
c.poe(pelos('jub', P, 'cab', .115, .026, seed=5, jit=.3, n=3), hw); P = []
for i in range(34): a = rd.uniform(-1.25, 1.25); v = rd.random(); P.append((V((math.sin(a)*.070, Y-.098-.050*v, .020+math.cos(a)*.066-.03*v)), (math.sin(a)*.5, -1.5, .35)))
c.poe(pelos('bar', P, 'cab', .125, .026, seed=9, jit=.25, n=3), lambda p: {'Head': sm(1.44, 1.60, p.y), 'UpperChest': 1-sm(1.44, 1.60, p.y)})
wb_ = lambda p: {'Head': .35+.65*sm(1.42, 1.60, p.y), 'UpperChest': .65*(1-sm(1.42, 1.60, p.y))}
for sg in (1, -1):
    c.poe(tubo('pt', [(sg*.026, Y-.125, .085, .030), (sg*.032, Y-.195, .110, .026), (sg*.034, Y-.225, .118, .015), (sg*.036, Y-.265, .122, .022), (sg*.036, Y-.325, .116, .002)], 'cab', 7, 13, aneis=.07), wb_); c.poe(torno('am', [(.018, -.015), (.022, -.008), (.022, .008), (.018, .015)], 'couro', 9, (sg*.034, Y-.225, .118)), wb_)
    c.poe(tubo('tr', [(sg*.092, Y+.06, .020, .012), (sg*.118, Y-.01, .020, .015), (sg*.122, Y-.10, .040, .014), (sg*.112, Y-.20, .075, .012), (sg*.108, Y-.26, .090, .002)], 'cab', 6, 15, aneis=.2), wb_)
# pelagem: ombros, braços inteiros, mãos e pés; cada camada cobre a raiz da outra
P = []
for i in range(92):
    x = u.x+.050+(l.x-u.x+.02)*rd.random(); a = rd.uniform(-.7, PI+.9); r_ = .062-.012*(x-u.x)/.25; P.append((V((x, u.y-.004+math.sin(a)*r_, u.z-.0+math.cos(a)*r_)), (1.3, math.sin(a)*.55, math.cos(a)*.55)))
c.par(pelos('pu', P, 'pelo', .070, .020, seed=3, jit=.35, n=3), lambda p: {'LeftUpperArm': 1-sm(l.x-.04, l.x+.04, p.x), 'LeftLowerArm': sm(l.x-.04, l.x+.04, p.x)}); P = []
for i in range(62): x = l.x+.015+(h.x-l.x-.045)*rd.random(); a = rd.uniform(0, 2*PI); r_ = .050-.055*(x-l.x)*.9; P.append((V((x, l.y+math.sin(a)*r_, l.z+math.cos(a)*r_)), (1.3, math.sin(a)*.5, math.cos(a)*.5)))
c.par(pelos('pf', P, 'pata', .062, .017, seed=4, jit=.35, n=3), 'LeftLowerArm')
P = [(V((sg*rd.uniform(.02, .15), 1.44-.05*rd.random(), .085+.02*rd.random())), (sg*.5, -1.4, .55)) for sg in (1, -1) for i in range(15)]; c.poe(pelos('pc', P, 'pelo', .085, .022, seed=6, jit=.3, n=3), 'UpperChest')
P = [(V((c.TO.x+rd.uniform(-.04, .045), .062-.02*rd.random(), rd.uniform(c.FO.z-.02, c.TO.z+.02))), (0, .25, 1)) for i in range(16)]; c.par(pelos('pp2', P, 'pe', .055, .015, seed=8, jit=.3, n=3), 'LeftFoot')
molda(c, {'Hips': (0, 1.02, -.04), 'Spine': (0, 1.18, -.03), 'Chest': (0, 1.38, -.02), 'UpperChest': (0, 1.60, -.01), 'Neck': (0, 1.88, .03), 'Head': (0, 2.00, .05), 'LeftShoulder': (.10, 1.83, -.03), 'LeftUpperArm': (.54, 1.79, -.02), 'LeftLowerArm': (1.02, 1.79, -.025), 'LeftHand': (1.50, 1.79, -.02), 'LeftUpperLeg': (.25, .99, -.04), 'LeftLowerLeg': (.25, .55, -.02), 'LeftFoot': (.25, .150, -.07), 'LeftToes': (.25, .030, .17)},
    {'*': (2.3, 1.5, 2.4), 'Hips': (2.15, 1.30, 2.3), 'Spine': (2.25, 1.75, 2.45), 'Chest': (2.4, 1.70, 2.6), 'UpperChest': (2.45, 1.45, 2.5), 'Neck': (2.0, 1.4, 2.0), 'Head': (1.95, 1.80, 1.95), 'LeftShoulder': (2.3, 1.65, 2.3), 'LeftUpperArm': (1.91, 2.2, 2.3), 'LeftLowerArm': (1.97, 2.6, 2.6), 'LeftHand': (2.0, 2.4, 2.3), 'LeftUpperLeg': (2.1, 1.03, 2.1), 'LeftLowerLeg': (1.95, .88, 1.95), 'LeftFoot': (2.0, 1.75, 1.85), 'LeftToes': (2.0, 1.75, 1.85)})
C.fecha(extra=dict(alt=2.3))
