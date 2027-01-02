# Pente-fino das 14 classes (versão 0102) — PARCIAL, interrompido pelo limite do plano

Só auditoria: nada foi editado no jogo. Testes: `t1.js` (rodou, sem erro no console) e `t2.js` (rodou, sem erro no console), com `h.js` e `lib.js`, nesta pasta.

## Confirmados (medidos no jogo + linha da causa)

### 1. Disciplinado: o "Corte Ricochete" (nível 24) nunca ricocheteia — gravidade: errado
- O jogador lê: "O corte de ar ricocheteia em até 3 inimigos."
- Prova (t1.js): um inimigo na frente e um de cada lado, a uns 4 m. Ordem frente/direita/esquerda. Como está: 5 / 0 / 0. O mesmo corte com `pc:1`: 8,1 / 8,1 / 0 (o terceiro estava a 8,01 m do segundo e o limite do salto é 8 m). Combo ○○○ de verdade: 26,5 / 0 / 0.
- Causa: `awSlash` sempre põe `pc:8` (atravessa 8) e o `projUpd` só ricocheteia com `if(a.rc>0&&!(a.pc>1))`.
- Correção (em `awStrike`, wi==1): `sc:.8,rc:AWK>=3?3:0})` => `sc:.8,rc:AWK>=3?3:0,pc:AWK>=3?1:8})`
- Atenção: o corte deixa de atravessar em linha e passa a saltar. Muda o dano por segundo; o robô NÃO foi rodado antes/depois.

### 2. Selvagem: mandar o animal quase não serve com o inimigo perto — gravidade: errado
- O jogador lê: "ele atropela o inimigo e fica lutando sozinho."
- Prova (t1.js): alvo a 3 m: o animal derruba o alvo, volta ao modo "seguir" em cerca de 0,6 s e não causa mais dano nenhum até o fim do teste (3,3 s). Alvo a 8 m: continua lutando os 6,5 s do teste, com o dano subindo de 0 a 20,7. Gasta 30 de energia nos dois casos.
- Causa: `anUpd`: `const q=nearest(22,an.x,an.z);if(!q||pd<3.5)an.mode=0;` (`pd` = distância até o jogador, que numa classe de perto está sempre ali).
- Correção proposta, NÃO testada: `if(!q||pd<3.5)an.mode=0` => `if(!q||pd>18)an.mode=0`
- Atenção: aumenta o dano da classe; medir com o robô antes de publicar.

### 3. Selvagem: "Fera Alfa" (nível 10) não deixa o animal maior — gravidade: errado (visual)
- O jogador lê: "O animal fica maior e ganha 40% de vida."
- Prova (t1.js): com o despertar ativo, a escala do boi é 1,5, igual ao tamanho normal dele (`AN[0][2]`=1,5).
- Causa: o `awTick` põe a escala uma vez (`an.g.scale.setScalar(1.2)`), mas o `anUpd` a reescreve todo quadro (`an.g.scale.setScalar(AN[an.type][2])`). E 1,2 seria MENOR que o boi.
- Correção, não testada: no `anUpd`, `an.g.scale.setScalar(AN[an.type][2])` => `an.g.scale.setScalar(AN[an.type][2]*(AWK>=1?1.2:1))`; tirar o `if(an.g)an.g.scale.setScalar(1.2)` do `awTick`.

### 4. Selvagem: a vida do animal sobe 40% sozinha a cada recálculo de atributos — gravidade: incomoda (ajuda o jogador sem querer)
- Prova (t1.js): vida do animal 40 => 56 e 150 => 210 só por chamar `xApply()`, depois do nível 10. `xApply` roda ao subir de nível, entre outros casos.
- Causa: `xApply` devolve `an.max` ao valor base e o `awTick` multiplica de novo, inclusive a vida: `an.hp=Math.min(an.max,an.hp*1.4)`.
- Correção, não testada: no `xApply`, `[an.type|0]*PMX/100)` => `[an.type|0]*PMX/100*(AWK>=1?1.4:1))`; no `awTick`, apagar o bloco `if(an.awB!==an.max){...}`.

### 5. Necromante: lacaio já invocado não ganha vida quando o dono sobe de nível — gravidade: errado
- Prova (t2.js): zumbi chamado no nível 24 com 180 de vida; no nível 39 (vida máxima do dono de 198 para 258) o mesmo zumbi continua com 180, e um novo nasce com 235 (+30%).
- Causa: `summon` calcula `max:mh` uma vez; na busca pelo código, `mnClear()` só é chamado no `restart`, então o lacaio passa de fase com a vida velha. O caso da "Matilha" (+30%) deve ser igual, mas não foi testado.
- Correção proposta, NÃO testada: no `mnUpd`, no começo do laço dos lacaios, recalcular `max` com a mesma conta do `summon` e somar a diferença em `hp`. Deixa a classe mais resistente: medir.

### 6. Maquinista: "Engrenagens Afinadas" dá 41% à torreta explosiva, não 20% — gravidade: errado (número)
- Prova (t2.js), dano com o despertar dividido pelo dano sem ele: fogo 1,20, flechas 1,20, explosiva 1,41, veneno 1,17, gelo 1,19.
- Causa: o bônus entra duas vezes, em `lm` e em `dm` (`dm:2.6*lm*dm`).
- Correção, não testada: `dm:2.6*lm*dm` => `dm:2.6*lm*csDm()`. Enfraquece a torreta explosiva em ~17% a partir do nível 24.

### 7. Maquinista: o menu das máquinas mostra metade das peças com a "Reciclagem" — gravidade: incomoda
- Prova (t2.js): máquina de 40 peças; o menu mostra +20 e o desmonte devolve 40.
- Causa: `mqmUI` divide sempre por 2; `csKill` usa `(wi==12&&AWK>=9?1:2)`.
- Correção, não testada: no `mqmUI`, `(c.upT>0?c.upC||0:0))/2)` => `(c.upT>0?c.upC||0:0))/(AWK>=9?1:2))`

## NÃO confirmados (só leitura do código; testar antes de mexer)
- Maquinista "Reciclagem": o △ numa máquina quebrada usa `Math.floor(c.sp/2)` em `mqTri`, ou seja, metade. O meu teste falhou (a máquina não chegou a quebrar e o △ melhorou a torreta).
- Mago, Enfeitiçar: escolhe o inimigo mais perto sem pular chefe, e o chefe anula o efeito: gastaria 16 de mana à toa.
- Mago: a recarga é por botão (`CD['m'+k]`), não por elemento: Enfeitiçar (6 s) travaria também a Bola de Fogo. E um toque feito na recarga é apagado, sem guardar o pedido.
- Mago: Arquimago e Eco Arcano repetiriam também o Teleporte (dois saltos seguidos). No cooperativo, o Teleporte vai para o aliado; o texto diz "longe do inimigo mais perto".
- Monge, Voadora: texto "até 14 m", mas o avanço é limitado a 34 m/s por 0,25 s (8,5 m); acertaria de longe sem chegar. No online, o orbe da defesa cura só os aliados, não o próprio Monge.
- Habilidades que não crescem com o bônus de dano: `boom`, `dmgE`, `stab` e `blink` não usam `RC.phy`/`RC.mag` (Escudada, Estocada e Passo das Sombras após a adaga, Voadora, salto explosivo e explosão final do Corrompido). No nível 30 da fase 5, sem itens, o bônus já era +137%. Pode ser escolha de balanceamento: medir antes.
- Arqueiro, "Olho de Águia": texto "30% mais alcance"; velocidade e tempo sobem 30% cada, o que daria 69%.
- Armadilheiro, Laço: sem alvo ou em recarga não avisa nada.

## Falta olhar
- Confirmar a lista acima.
- Golpe que não sai: sequências no teclado, controle e toque; no ar, montado, transformado, sem recurso, depois de apanhar. Não rodei `novo.js`, `pad.js`, `ck.js` nem `mg.js`; só vi as saídas antigas guardadas em `tk/`, todas sem falha.
- Estado preso: morrer/reviver, trocar de fase, loja, pausa.
- Habilidades do nível 100 em jogo (li só os textos) e maestrias.
- Números das magias, flechas, armadilhas, torretas, totens e invocações medidos contra o texto.
- Dano por segundo, golpes inúteis ou fortes demais, resposta a voador/à distância/chefe, e sensação (atraso, giro, pé deslizando).
- Robô antes/depois para os itens 1, 2, 5 e 6.

## Lido no código e de acordo com o texto (sem medir)
Guardião: atordoar da Escudada, Corte em X, Bastião. Berserk: Frenesi com 4 golpes, Ceifador em redemoinho. Assassino: Leque Mortal com 5 facas, Rajada com 4 estocadas. Xamã: limites da cadeia (7 e 12) e quarto totem. Monge: Transe de 15 s. Necromante: demônio por 9 s.
