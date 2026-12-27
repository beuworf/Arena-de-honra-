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
'1-navegador':[(0,'Fiz um RPG que roda no navegador.','I made this RPG, and it runs in your browser.'),(1,'São catorze classes,','Fourteen classes.'),(3,'oito chefes finais,','Eight final bosses.'),(4,'dá pra jogar com os amigos,','Play it with friends,'),(5,'e até derrubar a vila inteira.','or knock down the whole village.'),(6,'Sem instalar nada.','Nothing to install.'),(7,'E aí, você consegue passar da primeira fase?','Can you beat the first stage?')],
'2-derruba-a-vila':[(0,'A missão é salvar a vila.','Your job: save the village.'),(1,'Mas dá pra derrubar tudo.','But you can tear it all down.'),(2,'Casa por casa.','House by house.'),(3,'Os templos também.','Temples too.'),(4,'E ainda tem conquista por isso.',"There's even an achievement for it."),(5,'E aí, salvar ou derrubar?','So, save it, or wreck it?')],
'3-classes':[(i,*n.replace('Berserk|','Bersérk|').split('|')) for i,n in enumerate(NC)]+[(14,'Qual é a sua? Comenta aí!','Which one are you?')],
'4-herois-mortos':[(0,'Eles já foram heróis.','They used to be heroes.'),(1,'E lutam com as mesmas classes que você.','Now they fight with your own classes.'),(3,'Quanto mais pontos você faz, mais deles aparecem.','The more you score, the more of them show up.'),(4,'Você encara?','Would you face them?')],
'5-com-amigos':[(0,'Marca o amigo que ia morrer primeiro!','Tag the friend who would die first!'),(1,'Ninguém precisa instalar nada.','Nobody has to install anything.'),(2,'Cria a sala, e passa o código.','Make a room, and share the code.'),(3,'Sem ninguém agora? O jogo manda aliados.','No friends online? Bring AI allies.'),(5,'Chama a galera!','Bring your friends!')],
'6-oito-chefes':[(0,'Brunilda.','Brunhilda.'),(1,'O Cavaleiro Sombrio.','The Dark Knight.'),(2,'O Faraó.','The Pharaoh.'),(3,'As Sentinelas do Portão.','The Gate Sentinels.'),(4,'O Demônio do Castelo.','The Castle Demon.'),(5,'Nicolau, o Andarilho.','Nicholas, the Wanderer.'),(6,'Jack Geisel.','Jack Geisel.'),(7,'E Sepúlvia.','And Sepulvia.'),(8,'Até qual você chega?','How far can you get?')],
'7-voando':[(0,'Mexi na reação dos inimigos.','I reworked how enemies get hit.'),(1,'Agora eles voam,','Now they fly,'),(2,'caem de costas, ou girando.','and land on their back, or spinning.'),(3,'E cada classe derruba de um jeito.','And every class hits differently.'),(6,'A atualização é de graça!','The update is free!')],
}
