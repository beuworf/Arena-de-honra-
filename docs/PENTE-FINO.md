# Pente-fino (começou em 02/01/2027, sobre a versão 0102)

Diário de trabalho: atualizado antes de começar e depois de terminar cada etapa. Se o trabalho parar no meio, continue daqui.

Pedido do dono: pente-fino de melhorias no jogo; bugs; erros de design de fase e personagem; conferir se todas as passivas dos itens cumprem o texto em todas as classes. Depois: no solo com BOTs, deixar só as 3 últimas inteligências. Passar para o principal só com o "pode" dele.

## Situação das etapas
- [x] Medir, botão por botão, quais golpes das 14 classes acionam as passivas (`ferramentas/pente-fino/cob.js`)
- [x] Medir se o atributo de dano dos itens chega em cada golpe (`ferramentas/pente-fino/esc.js`)
- [x] Auditorias por agentes (parciais, paradas pelo limite): relatórios em `ferramentas/pente-fino/relatorios/`; cada um termina com a lista "falta olhar"
- [x] BOTs: só Normal, Esperta e Mestre (quem tinha "Fácil" salvo passa para Normal)
- [x] Achados 1 e 2 corrigidos e APLICADOS no `index.html` do teste (ainda com SWV 0102). Testes: sintaxe, 190 + 67 + 53 verificações, 0 falhas
- [x] Força antes x depois (robô "bom", Normal, fases 1 a 3, 3 partidas cada, classes 2, 5, 8, 10 e 13): tempo igual dentro da variação, nenhuma disparou. Limite da medida: o robô usa pouco os especiais; não cobre Difícil nem fases 4 a 8
- [x] Testes completos repetidos depois das correções de classe
- [ ] PRÓXIMO: conferir uma a uma as 95 passivas contra o texto (números, tempos, alcance)
- [ ] Aplicar o que os agentes acharem, depois de conferir cada item
- [x] 0102b montada no teste (SWV, rótulo, 5 idiomas, zip conferido: 626 arquivos, duas partidas de entrada real sem erro)
- [ ] Ao fechar o resto: traduções (en, es, ja, ru, zh), testes completos, versão 0102b, pacote do itch

Como rodar as medidas: `CL=8 node tt.js cob.js` (precisa de `LAB_NM` apontando para os `node_modules` com three e playwright; `T_HTML` escolhe outro index.html).

## Pedido novo (02/01, na frente da fila)
- [x] APLICADO (`aplica3.py`; era real: perdia 15% sem bônus, 37% com +100% e 43% com +200%; agora 0%): um amigo do dono sente que, ao ACERTAR, cada golpe dá uma pausa e perde velocidade (no vazio é fluido), no Monge e no Disciplinado. Suspeita: pausa de impacto `hs` (tempo fixo, não diminui com a velocidade de ataque). Medir golpes por segundo no vazio x acertando, com velocidade 0/50/100% (`ferramentas/pente-fino/ritmo.js`). **Decisão do dono: a pausa de impacto deve afetar só os inimigos; o herói nunca para.** Plano: `strike` passa a marcar `e.hz` em cada inimigo atingido; os outros usos de `hs` param todos os inimigos; `loopBody` deixa de zerar `dt`.
- [x] Robô no Difícil ("bom", fases 1 a 3, 3 partidas), segundos antes > depois: Monge 783>687, Disciplinado 790>680, Guardião 955>833, Assassino 585>500, Paladino 858>782 (2 partidas). Ninguém morreu nem antes nem depois. As classes corpo a corpo terminam 9 a 15% mais rápido; sem ajuste de dano por enquanto, esperar o teste do dono e do amigo. Zip 0102b entregue em 02/01.

## Achado 1: golpes especiais não acionam itens (confirmado)
`pasHit` (passivas ao acertar) e `pasMulI` (multiplicadores dos itens) só são chamados em `strike`, `projUpd`, `dmg` (magia), raios do Xamã e tornado. Os especiais físicos usam `dmgE` e `boom`, que não chamam nenhum dos dois; alguns fazem `e.hp-=` direto.
Golpes medidos com dano e zero passivas:
- Guardião: escudada. Disciplinado: Investida (`stgHit`). Berserk: E/R/Q, salto heroico. Arqueiro: salto. Selvagem: ordens do animal (R e Q).
- Assassino: □ (`stab`), ✕□ (`blink`), △△△. Paladino: salto protetor (`palLeap`). Monge: R, Q, ✕△, ✕□.
- Necromante: explosão sombria (`darkBoom`). Corrompido: palma (△), feixe do olho (□), tentáculo (R), investida gigante. Armadilheiro: armadilhas, tronco, laço, bomba aérea.
Ficam de fora de propósito: lacaios, torretas e golens (têm itens próprios), efeitos dos próprios itens, golpes extras dos despertares (`scmb=1`).

Plano da correção: gancho em `dmgE` e `boom` quando há `cmv` e não há `scmb` (= golpe do próprio jogador): multiplica por `pasMul(e)` e chama `pasHit(e,'m',dano)`, no máximo uma vez por inimigo por quadro; armadilhas com `NCG=1` (não gastam carga de "próximo acerto"); cuidado com `awClap` e `xamUpd`, que já chamam `xamPas`. Os que fazem `e.hp-=` direto recebem a chamada no lugar.

## Achado 2: especiais ignoram +% de dano dos itens E do nível (confirmado)
Mesmo botão medido com 0% e com +100% de dano: ficou igual (x1,0) em: Assassino □, E e ✕□ (`stab`, `blink`); Monge R, Q, ✕△ e ✕□ (`pugil`); Corrompido △ e R (`corrUpd` palma, `corrDash` tentáculo e explosão final). Pelo código, também: escudada (`shieldBash`) e salto protetor (`palLeap`). Correção: multiplicar por `(1+RC.phy)` em cada um. Como o nível também entra em `RC.phy`, esses golpes ficavam cada vez mais fracos ao longo da partida: medir o tempo dos chefes depois (ordem combinada: Brutamontes > Lutadores > Magos > Arqueiros > Assassinos, do mais lento ao mais rápido).

## Lista para aplicar (achados dos agentes, medidos no jogo por eles; conferir cada um antes)
1. ✅ FEITO (medido) Disciplinado, "Corte Ricochete" (nível 24): nunca ricocheteia (sai com `pc:8`, só vale com `pc` até 1).
2. ✅ FEITO (medido) Selvagem, mandar o animal com inimigo a 3 m: derruba e volta sem lutar (`pd<3.5` no `anUpd`).
3. ✅ FEITO (medido) Selvagem, "Fera Alfa" (nível 10): o animal não fica maior (`anUpd` refaz o tamanho todo quadro).
4. ✅ FEITO (medido) Selvagem: vida do animal sobe 40% a cada `xApply` depois do nível 10 (não pode acumular).
5. ✅ FEITO (medido) Necromante: lacaio já invocado não ganha vida quando o dono sobe de nível.
6. ✅ FEITO (medido) Maquinista, "Engrenagens Afinadas": torreta explosiva ganha 41% em vez de 20% (bônus entra 2 vezes).
7. ✅ FEITO (medido) Maquinista, "Reciclagem": menu diz +20 peças, o desmonte devolve 40.
8. Fases: inimigos corpo a corpo presos atrás de obstáculos (fase 4: 11%; fase 1: 6%; fase 2: 3%) e alguns nascendo dentro de obstáculo (Capitão da fase 4, Campeão da 7, personagem da escolta).
9. Fases 2 e 6: distância da escolta varia demais (21 a 104 m).
10. ✅ FEITO (falta olhar a foto) Castelo com clima neve (4ª volta) fica com o chão branco puro: em `wxApply`, a regra `P.gm&&i<5` pega o índice 4; usar cor cinza `0x9a9eb0` no Castelo.
11. ✅ FEITO Subtítulo do poder "Pontos em Dobro" sai com letra serifada comum; conferir os outros poderes raros.
Suspeitas só de leitura estão nos relatórios (Mago: Enfeitiçar em chefe; Monge: Voadora 8,5 m x texto 14 m ✅ FEITO, falta medir; aviso curto das garras do Jack Geisel no Difícil etc.).
Fora do pedido de correção, de propósito: as ordens do animal do Selvagem não acionam itens (é aliado, como os lacaios).
