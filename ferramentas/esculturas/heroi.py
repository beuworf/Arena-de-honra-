# O corpo padrão do jogo (herois_m: corpo, mãos, rosto, olhos, cabelos) como peça de escultura: mesma malha, mesmos pesos e mesma pintura do herói,
# em outra cor de pele. Usado nos chefes humanos (Nicolau e Jack). Também: dedos dobrados, corpo mais largo e desenhos colados na pele.
import json, base64, struct, os, tempfile
from pecas import *
import urso_med
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
T_ = {5126: '<f4', 5123: '<u2', 5121: 'u1', 5125: '<u4'}; N_ = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)
class Heroi:
    def __init__(s, c, arq='herois_m'):
        s.c = c; s.N, s.par, s.L, s.W, s.g = urso_med.esq(arq); b = base64.b64decode(json.load(open(os.path.join(urso_med.R, arq+'.json')))['b']); s.B = b[28+struct.unpack('<I', b[12:16])[0]:]; s.jn = [s.N[j]['name'] for j in s.g['skins'][0]['joints']]; s.ix = {x.get('name'): i for i, x in enumerate(s.N)}
        x = json.load(open(os.path.join(urso_med.R, 'corpo_inteiro.json')))['m']; s.cheio = np.frombuffer(base64.b64decode(x['x']), '<u2').reshape(-1, 3).astype(int); s.bvh = None
    def ler(s, i): a = s.g['accessors'][i]; v = s.g['bufferViews'][a['bufferView']]; n = N_[a['type']]; d = np.dtype(T_[a['componentType']]); st = v.get('byteStride') or d.itemsize*n; o = v.get('byteOffset', 0)+a.get('byteOffset', 0); return np.stack([np.frombuffer(s.B, d, n, o+k*st) for k in range(a['count'])]).astype(float if d.kind == 'f' else int)
    def img(s, mat_, forca=1):
        """pintura de um material do herói, com o brilho médio anotado (para trocar a cor)"""
        m = next(m for m in s.g['materials'] if m['name'] == mat_); i = s.g['images'][s.g['textures'][m['pbrMetallicRoughness']['baseColorTexture']['index']]['source']]; v = s.g['bufferViews'][i['bufferView']]; o = v.get('byteOffset', 0); f = os.path.join(tempfile.gettempdir(), 'hero_%s.jpg' % mat_); open(f, 'wb').write(s.B[o:o+v['byteLength']]); im = bpy.data.images.load(f, check_existing=False)
        x = np.empty(im.size[0]*im.size[1]*4, dtype=np.float32); im.pixels.foreach_get(x); x = x.reshape(-1, 4)[:, :3]; l = np.where(x <= .04045, x/12.92, ((x+.055)/1.055)**2.4)@np.array([.2126, .7152, .0722]); im['media'] = float(np.median(l[l > .01])); im['forca'] = forca; return im
    def junta_(s, n): t = s.W(s.ix[n]).translation; return V((-t.x, t.y, -t.z))
    def malha(s, nome, m, fica=None, cheio=False, move=None, red=1):
        """traz uma malha do arquivo do herói; fica(p, osso) = quais pontos entram; move(p, n, pesos) = ponto novo; m = material ou função(centro da face, osso) -> material"""
        i = s.ix[nome]; p = s.g['meshes'][s.N[i]['mesh']]['primitives'][0]; at = p['attributes']; M = s.W(i); P = s.ler(at['POSITION']); U = s.ler(at['TEXCOORD_0']); I = s.ler(p['indices']).reshape(-1, 3); I = np.concatenate([I, s.cheio]) if cheio else I
        P = [M@V(q) for q in P] if 'skin' not in s.N[i] else [V(q) for q in P]; P = [V((-q.x, q.y, -q.z)) for q in P]
        if 'JOINTS_0' in at: J, W = s.ler(at['JOINTS_0']), s.ler(at['WEIGHTS_0']); PW = [{} for _ in P]; [PW[k].__setitem__(s.jn[J[k][c]], PW[k].get(s.jn[J[k][c]], 0)+W[k][c]) for k in range(len(P)) for c in range(4) if W[k][c] > 0]
        else: PW = [{'Head': 1}]*len(P)
        ch = {}; nv, V0, W0 = [], [], []   # junta os pontos repetidos nas costuras da pintura
        for k, q in enumerate(P):
            t = tuple(round(x*20000) for x in q)
            if t not in ch: ch[t] = len(V0); V0.append(q); W0.append(PW[k])
            nv.append(ch[t])
        D = [max(d, key=d.get) for d in W0]; ok = [fica is None or fica(q, d) for q, d in zip(V0, D)]; bm = bmesh.new(); F, vis = [], set()
        for t in I:
            f = [nv[k] for k in t]
            if len(set(f)) == 3 and all(ok[k] for k in f) and tuple(sorted(f)) not in vis: vis.add(tuple(sorted(f))); F.append((f, t))
        us = sorted({k for f, _ in F for k in f}); mp = {k: i for i, k in enumerate(us)}; me = bpy.data.meshes.new(nome); me.from_pydata([b_(V0[k]) for k in us], [], [[mp[k] for k in f][::1] for f, _ in F]); me.update(); uv = me.uv_layers.new(name='orig')
        for pf, (f, t) in zip(me.polygons, F):
            for li, k in zip(pf.loop_indices, t): uv.data[li].uv = (U[k][0], 1-U[k][1])
        W1 = [W0[k] for k in us]; mt = [m] if isinstance(m, str) else list(dict.fromkeys(m(V(a_(pf.center)), D[f[0]]) for pf, (f, _) in zip(me.polygons, F)))
        for x in mt: me.materials.append(MT[x])
        for pf, (f, _) in zip(me.polygons, F): pf.use_smooth = True; pf.material_index = 0 if isinstance(m, str) else mt.index(m(V(a_(pf.center)), D[f[0]]))
        if move:
            nn = [a_(v.normal) for v in me.vertices]; np_ = [move(a_(v.co), nn[i], W1[i]) for i, v in enumerate(me.vertices)]
            for v, q in zip(me.vertices, np_): v.co = b_(q)
            me.update()
        o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); W2 = [s.corpo_w(d) for d in W1]
        if red < 1:   # menos triângulos; os pesos vêm dos pontos originais mais próximos
            kd = KDTree(len(me.vertices)); [kd.insert(v.co, i) for i, v in enumerate(me.vertices)]; kd.balance(); mods(o, ('DECIMATE', dict(ratio=red))); W3 = []
            for v in o.data.vertices:
                d = {}
                for _, i, x in kd.find_n(v.co, 3):
                    for b, y in W2[i].items(): d[b] = d.get(b, 0)+y/(x+1e-4)
                L = sorted(d.items(), key=lambda x: -x[1])[:4]; t = sum(x for _, x in L); W3.append({b: x/t for b, x in L})
            W2 = W3
        s.c.P.append((o, W2)); return o
    def corpo_w(s, d):   # os dedos já vêm dobrados: seguem a mão
        r = {}
        for k, x in d.items(): k = k if k in s.c.J else (('Left' if k.startswith('Left') or k.endswith('_l') else 'Right')+('Toes' if 'ball' in k else 'Hand') if k != 'Root' else 'Hips'); r[k] = r.get(k, 0)+x
        L = sorted(r.items(), key=lambda x: -x[1])[:4]; t = sum(x for _, x in L); return {k: x/t for k, x in L}
    def dedos(s, graus=(22, 30, 24), polegar=(10, 14, 10), abre=0):
        """devolve move(p,n,pesos) que dobra os dedos das duas mãos (a pose em T tem os dedos esticados)"""
        X = {}
        for sd, sg in (('Left', 1), ('Right', -1)):
            for dn in ('Index', 'Middle', 'Ring', 'Little', 'Thumb'):
                A = Matrix()
                for k, seg in enumerate(('Proximal', 'Intermediate', 'Distal')):
                    b = sd+dn+seg; j = s.junta_(b)
                    if dn == 'Thumb': R = Matrix.Rotation(math.radians(polegar[k])*sg, 4, V((0, 1, .25)).normalized()) if k else Matrix.Rotation(math.radians(polegar[0]), 4, V((.6*1, 0, .5*sg)).normalized())
                    else: R = Matrix.Rotation(-math.radians(graus[k])*sg, 4, V((0, 0, 1)))@(Matrix.Rotation(math.radians(abre*(1.5-('Index', 'Middle', 'Ring', 'Little').index(dn)))*-sg, 4, V((0, 1, 0))) if k == 0 else Matrix())
                    A = A@Matrix.Translation(j)@R@Matrix.Translation(-j); X[b] = A
                X[{'Index': 'index', 'Middle': 'middle', 'Ring': 'ring', 'Little': 'pinky', 'Thumb': 'thumb'}[dn]+'_04_leaf_'+sd[0].lower()] = A
        s.X = X
        def f(p, n, w):
            q = V((0, 0, 0)); t = 0
            for b, x in w.items(): q += (X[b]@p if b in X else p)*x; t += x
            return q/t
        return f
    def ponta(s, lado, dn, r=0):
        """ponta e direção do dedo já dobrado"""
        lf = {'Index': 'index', 'Middle': 'middle', 'Ring': 'ring', 'Little': 'pinky', 'Thumb': 'thumb'}[dn]+'_04_leaf_'+lado[0].lower(); A = s.X[lado+dn+'Distal']; a, b = A@s.junta_(lado+dn+'Distal'), A@s.junta_(lf); return b, (b-a).normalized()
    # ---- desenhos na pele
    def alvo(s, *obs):
        """superfície onde os desenhos são colados"""
        vs, fs = [], []
        for o in obs:
            k = len(vs); vs += [a_(v.co) for v in o.data.vertices]; fs += [[k+i for i in f.vertices] for f in o.data.polygons]
        s.bvh = BVHTree.FromPolygons(vs, fs)
    def cola(s, p, eixo): q = s.bvh.ray_cast(V(p), (V(eixo)-V(p)).normalized(), 1); return (q[0], q[1]) if q[0] else (None, None)
    def risco(s, pts, larg, m, eixo, folga=.0022, passo=.012, afina=0, par=False, nome='risco'):
        """fita colada na pele: pts = pontos fora do corpo; eixo(p) = ponto do miolo para onde olhar"""
        Q_ = []
        for a, b in zip(pts, pts[1:]):
            a, b = V(a), V(b); n = max(1, int((b-a).length/passo)); Q_ += [a.lerp(b, i/n) for i in range(n)]
        Q_.append(V(pts[-1])); H = [s.cola(q, eixo(q)) for q in Q_]; bm = bmesh.new(); ant = None; N1 = len(Q_)-1
        for i, (h, no) in enumerate(H):
            if h is None: ant = None; continue
            no = no if no.dot(Q_[i]-h) > 0 else -no; a = H[max(0, i-1)][0] or h; b = H[min(N1, i+1)][0] or h; t = (b-a); t = t.normalized() if t.length > 1e-6 else V((0, 1, 0)); l = t.cross(no).normalized(); w = larg*(1-afina*abs(2*i/N1-1)**1.5)*.5; v = []
            for sd in (-1, 1):
                q = h+l*w*sd; z = s.bvh.find_nearest(q); r = z[0] if z[0] else q; r2 = z[1] if z[0] and z[1].dot(no) > 0 else no; v.append(bm.verts.new(b_(r+r2*folga)))
            if ant: bm.faces.new((ant[0], ant[1], v[1], v[0]))
            ant = v
        if not bm.faces: bm.free(); return None
        me = bpy.data.meshes.new(nome); bm.normal_update(); bm.to_mesh(me); bm.free(); me.materials.append(MT[m]); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o)
        for f in me.polygons:   # sempre virada para fora
            c = a_(f.center); f.use_smooth = True
            if a_(f.normal).dot(c-V(eixo(c))) < 0: f.flip()
        return (s.c.par if par else s.c.poe)(o, s.c.wb)
def molda(c, J2, S):
    """Muda as proporções de tudo o que já foi esculpido: J2 = juntas novas (só as que mudam), S = osso -> (largura x, altura y, fundo z). Vale para o lado esquerdo e é espelhado."""
    A = {b: V(q[1]) for b, q in c.J.items()}; Z = dict(A); K = {}
    for b in A:
        e = b.replace('Right', 'Left'); f = -1 if b.startswith('Right') else 1
        if e in J2: q = J2[e]; Z[b] = V((q[0]*f, q[1], q[2]))
        K[b] = V(S.get(e, S['*']))
    for o, W in c.P:
        for v, d in zip(o.data.vertices, W):
            p = a_(v.co); q = V((0, 0, 0)); t = 0
            for b, x in d.items(): e = p-A[b]; k = K[b]; q += (Z[b]+V((e.x*k.x, e.y*k.y, e.z*k.z)))*x; t += x
            v.co = b_(q/t)
        o.data.update()
    c.J = {b: (q[0], tuple(Z[b])) for b, q in c.J.items()}
