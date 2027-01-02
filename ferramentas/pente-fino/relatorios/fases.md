# Pente-fino: fases, missões e chefes (versão 0102) - PARCIAL, interrompido pelo limite semanal

Auditoria só: nada foi editado no jogo. Nenhuma partida completa do robô foi jogada e nenhum chefe foi testado em jogo.
O que existe: 2 testes de mapa no jogo (t1.js nas fases 1 a 8; t2.js nas fases 1 a 6) e a leitura do código de fases, missões e chefes.

## Medido no jogo

### 1. Inimigo corpo a corpo fica preso atrás de casa, muro ou pedra e não chega (incomoda)
- O que o jogador vê: parado num lugar, parte da horda não chega; quando o jogo pede "derrote os inimigos que restaram", pode sobrar um longe.
- Prova (t/t2.js): herói parado em 14 pontos sorteados por fase, 14 inimigos por ponto (12 comuns e 2 grandes), 25 s, sem missão.
  Não chegaram a 3,5 m: fase 1 = 12 de 196 (6%); fase 2 = 6 (3%); fase 3 = 3 (1,5%); fase 4 = 21 (11%); fases 5 e 6 = 2 cada (1%). Metade dos que chegam leva 7 a 8 s.
  Exemplo na fase 4: 4 inimigos parados perto de (11..13, 12..13), com o herói a 5 m, em (11,17).
- Limite da prova: herói parado e imortal; são poucos pontos, e os presos vêm juntos no mesmo ponto. Com o herói andando deve ser menos (não medido).
- Causa provável (lida, não isolada em teste): o inimigo anda reto para o alvo (`eSteerVec`) e só é empurrado para fora do obstáculo (`pushB(e,.5,ex0,ez0)`), sem contornar.
- Não trava a partida, pelo código: em `fbTick`, `if(FBS.t>45&&left.some(o=>o.ms!=2))` tira quem sobrou depois de 45 s. A espera real não foi medida.
- Correção: sem texto exato ainda. Ideia: se não avançar por ~1 s com alvo longe, andar pela tangente do obstáculo (como o `nav` do tools/lab-bot.js).

### 2. Distância da escolta varia quase 4 a 5 vezes (melhoria)
- Prova (t/t1.js, 150 sorteios por fase, herói em ponto qualquer): fase 2 = 27 a 100 m (média 61); fase 6 = 21 a 104 m (média 59).
- Causa: `msGoal` sorteia entre todas as carroças/tendas a 30 m ou mais (`const F=L.filter(o=>ds(o)>=30)`), sem limite máximo.
- O NPC anda a 2,4 m/s, ou 1,6 com inimigo perto: 100 m são 42 a 63 s só andando (conta, não cronometrado). As duas missões são opcionais.
- Proposta, não testada: `ds(o)>=30)` => `ds(o)>=30&&ds(o)<=70)` (se não houver nenhuma, o código atual já cai no `L.slice(0,1)`, que é a MAIS longe; conferir).

### 3. Pontos de nascimento dentro de obstáculo (efeito não conferido)
- Capitão/Campeão da missão: fase 4 = 9 de 150 e fase 7 = 4 de 150 nasceram a 1 m ou mais da área andável (pior: 7,1 m, em (-8.7,61), na região do muro).
- NPC da escolta: fase 2 = 6 de 150 e fase 6 = 9 de 150 (pior: 4,1 m, fora do círculo do mapa).
- Só medi o instante do nascimento. O jogo empurra os dois a cada quadro (`pushB`/`bound`), então podem sair sozinhos. Falta rodar alguns segundos e ver.
- Importa mais na fase 4: o chefe final só vem depois do Capitão, e a regra dos 45 s não o remove (`ms!=2`).

### 4. Fase 8: o herói chega no mesmo ponto onde sobe o túmulo (efeito não conferido)
- Prova: chegada `PAR` = (0,-36) e túmulo `MSITE[7]` = (0,-36); com o túmulo de pé, a área livre mais perto fica a 2,25 m.
- O túmulo sobe com a missão (8 s de fase). Falta ver o que acontece com quem ficar parado ali.

## Conferido e certo (150 sorteios de missão por fase, fases 1 a 8)
- Relíquias, chaves, baú e Mímico: nenhum fora de alcance, já contando o lugar do chefe (sarcófago, jaula, gelo, túmulo).
- Destino da escolta, portais, runas, platôs, painéis das torretas, barris, para-raios e lanternas: todos alcançáveis.
- O herói alcança o raio de entrega dos lugares das fases 3, 4, 5 e 7.
- Fogos da fase 1: 67 de 750 ficaram a 1,5 a 2,1 m da área andável, por serem de parede; não testei se todo golpe curto alcança.
- Nenhum erro no console nos testes concluídos.

## NÃO CONFIRMADO (só leitura do código; testar antes de mexer)
- O chefe "B" pode devorar ou arremessar fogo da missão, barril e Mímico dormindo: os filtros não os excluem.
  Devorar: `if(!o.boss&&o.hp>0)` => `if(!o.boss&&o.hp>0&&!o.dorm&&!o.ms)`. Arremessar: `!o.boss&&o.k!='b'&&o.hp>0&&!o.thr` => o mesmo mais `&&!o.dorm&&!o.ms`.
  (isso também impede de devorar o Capitão, que hoje contaria como missão feita)
- Círculo Dourado (`zs` em `bmCast`) só confere a borda do mapa: pode cair em muro ou obstáculo; e parece explodir mesmo com o chefe já morto (35% da vida).
- Marca Explosiva: `if(!FBS.k&&!fbCur())continue` não barra depois que o chefe morre, porque não achei onde `FBS.k` é zerado.
- Jack Geisel, garras: aviso calculado de 0,42 s no Fácil, 0,36 s no Normal e 0,32 s no Difícil; abaixo de metade da vida, 0,37 / 0,31 / 0,28 s. Pode ser curto demais; medir com o robô.
- Demônio, fase da sombra: `e.shT` só zera quando a sombra some nessa checagem; a rodada seguinte pode durar menos de 25 s.
- Brunilda a 8,3-9 m: pelas distâncias, varrida, pancada e giro não alcançam; possível jeito bobo de ganhar de longe.
- Fases 3, 4, 5, 7 e 8: se a missão não foi feita antes do subchefe cair, as ondas param e o jogador a faz sem inimigos (possível tédio).

Lido e sem problema aparente: golpes de chefe simultâneos somam no máximo um teto por 0,3 s (`bossCap`); dois chefes mortos juntos não pulam o chefe final (`fbStart`).

## Falta olhar
1. t2.js nas fases 7 e 8 (interrompido).
2. Capitão e NPC que nascem dentro de obstáculo: saem sozinhos? Escolta de ponta a ponta, muitas vezes.
3. Todos os "não confirmado" acima.
4. Chefes em jogo: avisos na tela, atordoamento em cadeia, lugar seguro, troca de forma, peças que sobram.
5. Morrer, usar coração no meio da missão, e morrer junto com o chefe.
6. Robô nas dificuldades 0, 1 e 2 (classes diretas `bom`, de estratégia `estrategico`), de fases diferentes: curva, tempo vazio, estratégias bobas.
7. Laço depois da fase 8 (fase 9 em diante).
8. Cooperativo: nada conferido além de leitura parcial.

## Como retomar
`. /tmp/claude-0/s/090670169378/scratchpad/env.sh; cd /tmp/claude-0/s/090670169378/scratchpad/pf/fases/t; node t1.js` (posições, fases 1-8) e `node t2.js 7,8` (inimigos que não chegam).
`../src/NN.txt` = seções do index.html com o número da linha. O scratchpad pode ser apagado se o ambiente reiniciar: guardar o que interessar em outro lugar.
