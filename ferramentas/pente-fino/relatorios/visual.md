# Pente-fino visual e interface: PARCIAL (interrompido pelo limite do plano, 02/01/2027, versão 0102)

Cobri só uma parte pequena do item 1 (fases no PC). Itens 2, 3, 4 e 5 não foram começados.
Nada foi editado no jogo. Nenhuma correção abaixo foi testada.

## Achados com foto

### 1. Castelo com neve: o chão fica branco puro (incomoda, raro)
- O que o jogador vê: na 4ª volta, o Castelo do Rei tem chão quase todo branco, sem desenho de piso. O cenário perde a cara de castelo.
- Prova: `prova1_castelo_neve_chao_branco.jpg` e `prova1b_castelo_neve_luta.jpg` (a segunda tem também o tom vermelho da morte). Lido no jogo: LV 29, cenário 4, clima "neve", cor do chão `ffffff`.
- Causa: `wxApply` (§03): `if(P.gm&&i<5&&typeof TSN!='undefined'){WX.gm0=GM.map;GM.map=TSN;GM.needsUpdate=true;GM.color.setHex(0xffffff)`. O Castelo é o índice 4 e entra na regra; `WXF[4]` tem 'neve' como 3º clima.
- Proposta (não testada): `GM.color.setHex(0xffffff)` => `GM.color.setHex(i==4?0x9a9eb0:0xffffff)`. Outra saída: trocar 'neve' em `WXF[4]` por um clima que combine com lugar fechado.
- Alcance: só na 4ª volta (e a cada 4 voltas depois). Vila e Deserto também podem ter neve; não olhei.

### 2. Subtítulo do "Pontos em Dobro" com a letra errada (incomoda)
- O que o jogador vê: o título usa a letra do jogo, mas a frase "Os pontos valem o dobro por mais 2 minutos." aparece numa serifada comum, tipo Times.
- Prova: `prova2_subtitulo_fonte_errada.jpg`.
- Causa: não procurei a linha. Hipótese: a frase do aviso grande ficou sem `font-family`. Os outros poderes raros devem usar o mesmo aviso; não conferi.

## Não confirmado (visto de relance, sem repetir)
- Castelo: a coluna perto da câmera cobre perto de um terço da tela nas fotos `pc_f8b.jpg` e `pc_f8c.jpg`. Foram tiradas com a câmera de cima (o robô liga `CAMV=0`), que não é a padrão.
- Vila: um pedaço da estrada de pedra aparece por cima do piso redondo da praça, embaixo na foto `t1.jpg`.

## Cuidado com as fotos
- `pc_f1` a `pc_f8`: o número não é a fase. O robô somou fases entre partidas; os LV calculados são 1, 2, 4, 7, 11, 16, 22 e 29 (só o 29 foi lido no jogo). Câmera de cima.
- `pc_v1` a `pc_v5` (a, b, c): fases 1 a 5 na 1ª volta, câmera padrão. Tiradas, mas ainda NÃO olhadas.
- Não serve como "está certo": nenhuma fase foi conferida por inteiro.

## Falta olhar
1. Fases: olhar `pc_v1` a `pc_v5`; fotografar 6, 7 e 8; todas as 8 no celular 844x390 na Baixa.
2. Inimigos comuns, elites, subchefes e os 9 chefes finais; avisos de ataque na cor de cada chão.
3. Os 14 heróis (R00 a R13) em movimento, nos dois corpos e em mais de uma raça.
4. HUD na luta cheia, loja, inventário, pausa, morte, vitória, conquistas, bestiário e configurações: PC, celular e 1024x600, com inglês e russo.
5. As 3 a 5 melhorias visuais.
6. Achar a linha do achado 2 e testar a correção do achado 1.

## Para retomar
- `bash reini.sh` abre o servidor de teste (1 navegador). Mandar código com `./r`: `await abre('pc'|'cel'|'nb')`, `await a.begin(classe,dif,'bom',fase,nivel,pontos)`, `await a.foto('nome')`.
- `srv.js` já chama `restart()` antes de cada partida e usa a câmera padrão. Roteiro das fases: `(echo "const FS=[6,7,8];"; cat fases.js) | ./r`.
