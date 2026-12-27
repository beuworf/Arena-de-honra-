# Roteiro da semana 1. Cada corte: (cena, início s, duração s, texto pt, texto en). '' = repete o texto anterior; None = sem texto
FIM=2.6
NC=['Guardião|Guardian','Disciplinado|Disciplined','Berserk|Berserk','Arqueiro|Archer','Selvagem|Wild','Assassino|Assassin','Mago|Mage','Paladino|Paladin','Monge|Monk','Necromante|Necromancer','Corrompido|Corrupted','Xamã|Shaman','Maquinista|Machinist','Armadilheiro|Trapper']
IN=[.4,.4,.2,.3,.3,.3,.2,.2,.2,.3,1.05,.3,.4,.3]
V={
'1-navegador':dict(mus='mus_combate',t0=8,cor=[
 ('b5',.3,2.2,'Eu fiz este RPG\ne ele roda\nno navegador','I made this RPG\nand it runs\nin your browser'),
 ('k6',.2,1.5,'14 classes','14 classes'),('k10',.95,1.2,'',''),
 ('b2',.3,1.9,'8 chefes finais','8 final bosses'),
 ('a1',.5,2.4,'Dá para jogar\ncom os amigos','Play it with friends'),
 ('d1',1.7,2.0,'E derrubar a vila\ninteira','And knock down\nthe whole village'),
 ('v3',.5,1.8,'No PC ou no celular,\nsem instalar nada','On PC or phone,\nnothing to install')],
 fim=('Você passa da\nprimeira fase?','Can you beat\nthe first stage?')),
'3-classes':dict(mus='mus_combate',t0=22,cor=[('k%d'%i,IN[i],1.35 if i in(0,13) else 1.12,*(n.split('|'))) for i,n in enumerate(NC)],topo=('Qual é a sua classe?','Which one are you?'),
 fim=('Comenta a sua','Comment yours')),
'7-voando':dict(mus='mus_chefe',t0=6,cor=[
 ('v3',.2,2.0,'Mexi na reação\ndos inimigos','I reworked how\nenemies get hit'),
 ('v1',.45,1.5,'Agora eles voam','Now they fly'),
 ('v2',.15,1.7,'Caem de costas,\nde bruços,\ngirando','On their back,\nface down,\nspinning'),
 ('k2',.2,1.9,'Cada classe\nderruba de um jeito','Every class\nhits differently'),('k8',.2,1.6,'',''),
 ('v3',.75,1.1,None,None)],
 fim=('Atualização de graça','Free update, out now')),
'4-herois-mortos':dict(mus='mus_chefe',t0=20,cor=[
 ('x0',.5,2.3,'Eles já foram\nheróis','They used to be\nheroes'),
 ('x1',1.7,1.3,'Eles usam\nas mesmas classes\nque você','They fight with\nyour own classes'),('x2',1.8,1.2,'',''),
 ('x3',.3,2.6,'Quanto mais pontos\nvocê faz, mais deles\naparecem','The more points\nyou score, the more\nof them show up')],
 fim=('Você encara?','Would you face them?')),
'2-derruba-a-vila':dict(mus='mus_combate',t0=40,cor=[
 ('d1',.2,1.5,'A missão é salvar\na vila','Your job is to save\nthe village'),
 ('d1',1.75,1.9,'Mas dá para\nderrubar tudo','But you can tear\nit all down'),
 ('d2',1.6,2.0,'',''),
 ('d3',1.6,2.0,'Templo também','Temples too'),
 ('d4',1.6,2.0,'E tem conquista\npor isso','There is an\nachievement for it')],
 fim=('Salvar ou derrubar?','Save it or wreck it?')),
'6-oito-chefes':dict(mus='mus_chefe',t0=32,topo=('Quantos você derruba?','How many can you beat?'),cor=[
 ('b1',.3,1.8,'1. Brunilda','1. Brunhilda'),('b2',.3,1.8,'2. Cavaleiro Sombrio','2. The Dark Knight'),('b3',.3,1.8,'3. Faraó','3. The Pharaoh'),('b4',.3,1.8,'4. Sentinelas\ndo Portão','4. The Gate\nSentinels'),
 ('b5',.3,1.8,'5. Demônio do Castelo','5. The Castle Demon'),('b7',.3,1.8,'6. Nicolau,\no Andarilho','6. Nicholas,\nthe Wanderer'),('b6',.3,1.8,'7. Jack Geisel','7. Jack Geisel'),('b8',.3,1.8,'8. Sepúlvia','8. Sepulvia')],
 fim=('Até qual você chega?','How far can you get?')),
'5-com-amigos':dict(mus='mus_combate',t0=55,cor=[
 ('a1',.4,2.6,'Marca o amigo\nque ia morrer\nprimeiro','Tag the friend\nwho would\ndie first'),
 ('a2',.4,2.6,'Ninguém precisa\ninstalar nada','Nobody has to\ninstall anything'),
 ('a3',.4,2.8,'Cria a sala\ne passa o código\nde 4 números','Make a room,\nshare the\n4-digit code'),
 ('a1',2.2,1.1,'Sem ninguém agora?\nO jogo manda aliados','No friends online?\nBring AI allies'),('a2',2.0,1.3,'','')],
 fim=('Chama a galera','Bring your friends')),
# ---- semana 2: temas dos vídeos antigos refeitos
'8-quatro-modos':dict(mus='mus_combate',t0=8,cor=[
 ('m1',.6,.6,'4 jeitos\nde jogar','4 ways\nto play'),('m2',.75,.55,'',''),('m3',1.0,.55,'',''),('m4',.8,.55,'',''),
 ('m1',.8,1.95,'1. Sozinho','1. Solo'),
 ('m2',.3,1.9,'2. Com os amigos','2. With friends'),
 ('m3',1.5,1.6,'3. 2 contra 2','3. 2 versus 2'),
 ('m4',.2,2.9,'4. Até a morte','4. To the death')],
 fim=('Qual é o seu?','Which one is yours?')),
'9-lendarios':dict(mus='mus_chefe',t0=6,cor=[
 ('l_ten',.25,2.3,'28 itens\nlendários','28 legendary\nitems'),
 ('l_sin',.05,1.35,'2 pensados para\ncada classe','2 made for\neach class'),('l_nuv',.3,.8,'',''),
 ('l_cra',.1,1.0,'Mas você só\npode ter 1','But you can\nonly carry 1'),('l_bes',.25,.9,'',''),
 ('l_sol',.1,.9,'Cada um muda\no seu jeito\nde lutar','Each one changes\nhow you fight'),('l_mac',.35,.8,'',''),('l_mat',.4,.8,'',''),('l_est',.85,.9,'',''),
 ('l_chf',1.1,1.4,'Escolha bem','Choose wisely')],
 fim=('Qual você\npegaria?','Which one would\nyou pick?')),
'10-selvagem':dict(mus='mus_combate',t0=22,cor=[
 ('s1',.35,2.1,'O Selvagem nunca\nluta sozinho','The Wild never\nfights alone'),
 ('s2',.25,2.0,'Os dois caçam\njuntos','They hunt\ntogether'),
 ('s3',.35,1.5,'Um usa a lança','One uses\nthe spear'),
 ('s4',.3,1.5,'O outro não\nsolta mais','The other never\nlets go'),
 ('s5',1.15,2.2,'E ainda cai\ndo céu','Then he drops\nfrom the sky')],
 fim=('Você ia de\nSelvagem?','Would you play\nthe Wild?')),
'11-arqueiro':dict(mus='mus_combate',t0=40,cor=[
 ('q1',.35,2.55,'Eles nem chegam\nperto','They never\nget close'),
 ('q2',.3,1.7,'Troca a flecha\nno meio do combo','Swap arrows\nmid-combo'),
 ('q2',2.0,1.0,'Uma explode','One explodes'),
 ('q3',.8,1.2,'Outra envenena','One poisons'),
 ('q4',.5,1.7,'Outra atravessa\ntodo mundo','One goes through\neveryone'),
 ('q5',.5,2.2,'Chegou perto\ndemais? Chute','Too close?\nKick')],
 fim=('Quantos você\nderruba?','How many can\nyou drop?')),
'12-guardiao':dict(mus='mus_chefe',t0=20,cor=[
 ('g1',.05,1.55,'Eles bateram\nno escudo','They hit\nthe shield'),
 ('g1',1.6,1.0,'Péssima ideia','Bad idea'),
 ('g2',.2,1.6,'Defende na\nhora certa','Block at the\nright moment'),
 ('g3',.4,1.6,'E devolve tudo','And give it\nall back'),
 ('g5',.4,1.9,'O Guardião\nnão recua','The Guardian\nnever backs down'),('g4',.5,1.2,'','')],
 fim=('Você aguenta a\nlinha de frente?','Can you hold\nthe front line?')),
'13-disciplinado':dict(mus='mus_chefe',t0=32,cor=[
 ('e1',.25,1.3,'Uma espada','One sword'),
 ('e1',1.55,1.1,'Nenhum escudo','No shield'),
 ('e2',.3,1.4,'Nenhum medo','No fear'),
 ('e4',.3,1.8,'Um golpe errado\ne acabou','One wrong move\nand it is over'),
 ('e3',.3,1.1,'Um golpe certo...','One right move...'),('e5',.4,1.7,'...e acabou\npra eles','...and they\nare done')],
 fim=('Encara o\nDisciplinado?','Dare to play the\nDisciplined?')),
'14-berserk':dict(mus='mus_combate',t0=55,cor=[
 ('z1',.25,2.15,'Não irrite\no Berserk','Do not make\nhim angry'),
 ('z2',.35,1.3,'Ele gira','He spins'),
 ('z3',.35,1.4,'Quebra o chão','Breaks the ground'),
 ('z4',.4,2.0,'E vira\num tornado','And becomes\na tornado'),
 ('z5',.3,2.0,'Parar?\nEle nem sabe\no que é isso','Stop? He does not\nknow the word')],
 fim=('Aguenta jogar\ncom ele?','Can you\nhandle him?')),
'15-chegada':dict(mus='mus_chefe',t0=0,vol='if(lt(t,7.4),.2,if(lt(t,20),min(1.7,.2+(t-7.4)*1.2),if(lt(t,23.3),max(.4,1.7-(t-20)*5),if(lt(t,26),1,.5))))',cor=[
 ('h1',.4,2.6,None,None),
 ('h2',.5,2.5,'Sozinho...\nde novo.','Alone...\nagain.'),
 ('h3',.2,3.0,'Ei. Olha pra\nesquerda.','Hey. Look to\nyour left.')]+[('p%d'%w,.12,1.0 if w!=1 else 1.2,*NC[w].split('|')) for w in(1,2,3,4,5,6,8,9,10,11,12,13)]+[
 ('h5',.2,3.6,'Agora sim.\nCom honra...','Now we fall\nwith honor...'),
 ('h6',.2,2.1,'ATACAR!','EVERYONE,\nCHARGE!')],
 sons=[(0,.3,'boss',.9),(1,.1,'parry',.2),(2,.05,'spell',.3),(2,2.3,'heavy',.4)]+[(i,.02,'spell',.65) for i in range(3,15)]+[(i,.5,['heavy','swing','parry'][i%3],.4) for i in range(3,15)]+[(15,.9,'boss',.6),(16,.1,'boss',1.),(16,1.1,'parry',.7),(16,1.3,'heavy',.8),(16,1.5,'hit',.8),(16,1.65,'crit',.8),(16,1.8,'parry',.7),(16,1.95,'heavy',1.)],
 fim=('Qual desses\né você?','Which one\nare you?')),
}
# Narração: (corte em que a fala começa, pt, en); corte = quantidade de cortes -> cartão do final. Quem gera é o narrar.py
FALA={
'15-chegada':[(1,'Sozinho... de novo.','Alone... again.'),(2,'Ei. Olha pra esquerda.','Hey. Look to your left.'),(15,'Agora sim. Com honra...','Now we fall with honor...'),(16,'Atacar!','Everyone, charge!'),(17,'Qual desses é você?','Which one are you?')],
'8-quatro-modos':[(0,'Quatro jeitos de jogar.','Four ways to play.'),(4,'Sozinho, contra a horda.','Solo, against the horde.'),(5,'Com os amigos, na mesma sala.','With friends, in the same room.'),(6,'Dois contra dois.','Two versus two.'),(7,'Ou todos contra todos, até a morte.','Or everyone for themselves, to the death.'),(8,'Qual é o seu?','Which one is yours?')],
'9-lendarios':[(0,'São vinte e oito itens lendários.','Twenty-eight legendary items.'),(1,'Dois foram pensados para cada classe.','Two were made for each class.'),(3,'Mas você só pode ter um.','But you can only carry one.'),(5,'Cada um muda o jeito de lutar.','Each one changes how you fight.'),(9,'Escolha bem.','Choose wisely.'),(10,'Qual você pegaria?','Which one would you pick?')],
'10-selvagem':[(0,'O Selvagem nunca luta sozinho.','The Wild never fights alone.'),(1,'Ele e a fera caçam juntos.','He and his beast hunt together.'),(2,'Um derruba com a lança,','One strikes with the spear,'),(3,'o outro não solta mais.','the other never lets go.'),(4,'E ainda cai do céu em cima deles.','Then he drops on them from the sky.'),(5,'Você ia de Selvagem?','Would you play the Wild?')],
'11-arqueiro':[(0,'Com o Arqueiro, eles nem chegam perto.','With the Archer, they never get close.'),(1,'Troca a flecha no meio do combo.','Swap arrows in the middle of a combo.'),(2,'Uma explode, outra envenena, outra atravessa todo mundo.','One explodes, one poisons, one goes through everyone.'),(5,'Chegou perto demais? Chute.','Too close? Kick.'),(6,'Quantos você derruba sem levar um golpe?','How many can you drop without getting hit?')],
'12-guardiao':[(0,'Eles bateram no escudo.','They hit the shield.'),(1,'Péssima ideia.','Bad idea.'),(2,'Defende na hora certa,','Block at the right moment,'),(3,'e devolve tudo.','and give it all back.'),(4,'O Guardião não recua.','The Guardian never backs down.'),(6,'Você aguenta a linha de frente?','Can you hold the front line?')],
'13-disciplinado':[(0,'Uma espada.','One sword.'),(1,'Nenhum escudo.','No shield.'),(2,'Nenhum medo.','No fear.'),(3,'Um golpe errado e acabou.','One wrong move, and it is over.'),(4,'Um golpe certo, e acabou pra eles.','One right move, and they are done.'),(6,'Encara o Disciplinado?','Dare to play the Disciplined?')],
'14-berserk':[(0,'Não irrite o Berserk.','Do not make the Berserker angry.'),(1,'Ele gira,','He spins,'),(2,'quebra o chão,','he breaks the ground,'),(3,'e vira um tornado.','and becomes a tornado.'),(4,'Parar? Ele nem sabe o que é isso.','Stop? He does not know the word.'),(5,'Aguenta jogar com ele?','Can you handle him?')],
'1-navegador':[(0,'Fiz um RPG que roda no navegador.','I made this RPG, and it runs in your browser.'),(1,'São catorze classes,','Fourteen classes.'),(3,'oito chefes finais,','Eight final bosses.'),(4,'dá pra jogar com os amigos,','Play it with friends,'),(5,'e até derrubar a vila inteira.','or knock down the whole village.'),(6,'Sem instalar nada.','Nothing to install.'),(7,'E aí, você consegue passar da primeira fase?','Can you beat the first stage?')],
'2-derruba-a-vila':[(0,'A missão é salvar a vila.','Your job: save the village.'),(1,'Mas dá pra derrubar tudo.','But you can tear it all down.'),(2,'Casa por casa.','House by house.'),(3,'Os templos também.','Temples too.'),(4,'E ainda tem conquista por isso.',"There's even an achievement for it."),(5,'E aí, salvar ou derrubar?','So, save it, or wreck it?')],
'3-classes':[(i,*n.replace('Berserk|','Bersérk|').split('|')) for i,n in enumerate(NC)]+[(14,'Qual é a sua? Comenta aí!','Which one are you?')],
'4-herois-mortos':[(0,'Eles já foram heróis.','They used to be heroes.'),(1,'E lutam com as mesmas classes que você.','Now they fight with your own classes.'),(3,'Quanto mais pontos você faz, mais deles aparecem.','The more you score, the more of them show up.'),(4,'Você encara?','Would you face them?')],
'5-com-amigos':[(0,'Marca o amigo que ia morrer primeiro!','Tag the friend who would die first!'),(1,'Ninguém precisa instalar nada.','Nobody has to install anything.'),(2,'Cria a sala, e passa o código.','Make a room, and share the code.'),(3,'Sem ninguém agora? O jogo manda aliados.','No friends online? Bring AI allies.'),(5,'Chama a galera!','Bring your friends!')],
'6-oito-chefes':[(0,'Brunilda.','Brunhilda.'),(1,'O Cavaleiro Sombrio.','The Dark Knight.'),(2,'O Faraó.','The Pharaoh.'),(3,'As Sentinelas do Portão.','The Gate Sentinels.'),(4,'O Demônio do Castelo.','The Castle Demon.'),(5,'Nicolau, o Andarilho.','Nicholas, the Wanderer.'),(6,'Jack Geisel.','Jack Geisel.'),(7,'E Sepúlvia.','And Sepulvia.'),(8,'Até qual você chega?','How far can you get?')],
'7-voando':[(0,'Mexi na reação dos inimigos.','I reworked how enemies get hit.'),(1,'Agora eles voam,','Now they fly,'),(2,'caem de costas, ou girando.','and land on their back, or spinning.'),(3,'E cada classe derruba de um jeito.','And every class hits differently.'),(6,'A atualização é de graça!','The update is free!')],
}
