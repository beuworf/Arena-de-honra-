# Pente-fino (começou em 02/01/2027, sobre a versão 0102)

Diário de trabalho: atualizado antes de começar e depois de terminar cada etapa. Se o trabalho parar no meio, continue daqui.

Pedido do dono: pente-fino de melhorias no jogo; bugs; erros de design de fase e personagem; conferir se todas as passivas dos itens cumprem o texto em todas as classes. Depois: no solo com BOTs, deixar só as 3 últimas inteligências. Passar para o principal só com o "pode" dele.

## Situação das etapas
- [x] Medir, botão por botão, quais golpes das 14 classes acionam as passivas (`ferramentas/pente-fino/cob.js`)
- [x] Medir se o atributo de dano dos itens chega em cada golpe (`ferramentas/pente-fino/esc.js`)
- [ ] EM ANDAMENTO: três auditorias por agentes (fases/chefes, kits das classes, visual)
- [ ] BOTs: tirar a inteligência "Fácil" (feito na cópia de trabalho, falta testar)
- [ ] EM ANDAMENTO: corrigir os golpes dos achados 1 e 2 (script `ferramentas/pente-fino/aplica1.py`)
- [ ] Aplicar o que os agentes acharem, depois de conferir cada item
- [ ] Traduções (en, es, ja, ru, zh), testes completos, versão 0102b, pacote do itch

Como rodar as medidas: `CL=8 node tt.js cob.js` (precisa de `LAB_NM` apontando para os `node_modules` com three e playwright; `T_HTML` escolhe outro index.html).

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
