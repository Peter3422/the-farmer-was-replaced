# The Farmer Was Replaced — automação com matriz de funções

Automação completa da fazenda no jogo **The Farmer Was Replaced**, que é programado numa linguagem quase idêntica a Python. Em vez de escrever um `if` para cada quadrado da fazenda, o cultivo inteiro é descrito como **dados**: uma matriz 12×12 em que cada célula guarda a função que deve rodar naquele quadrado.

> **Origem deste código:** transcrição visual de um vídeo que gravei explicando o código (Google Fotos, 25/05/2026, 4min11), reconstruída fielmente a partir do que aparece na tela. Os corpos de `arvore()` e `abobora()` seguem o mesmo molde lido em `cenoura()`/`grama()` no vídeo.

## Como funciona

### `Function.py` — o molde de cultivo

Todas as funções de plantio seguem o mesmo padrão:

1. Se o solo ainda não é terra arada (`Grounds.Soil`), ara com `till()`.
2. Se dá para colher (`can_harvest()`), colhe com `harvest()`.
3. Planta a entidade da função (`Entities.Carrot`, `Grass`, `Tree`, `Pumpkin`).
4. Se a água do quadrado está em `aguamx = 0.8` ou abaixo, rega com `use_item(Items.Water)`.

A função `n()` é o "nada de propósito": só colhe o que nasceu sozinho e mantém o solo arado, sem plantar nada.

### `MATRIZ.py` — o mapa e a serpentina

- Apelidos curtos para as funções: `ab` (abóbora), `ar` (árvore), `gr` (grama), `ce` (cenoura) e `n` (nada), para a matriz ficar legível como um desenho da fazenda.
- A matriz 12×12 é quase toda `n`, com um bloco 2×2 de `ab` (abóboras) nas linhas 3–4, colunas 5–6 — abóbora precisa de quadrados vizinhos para crescer grande, então o bloco é de propósito.
- Antes do loop, o drone volta à origem (0, 0) andando `West`/`North`.
- O loop infinito executa `matriz[pos_y][pos_x]()` — ou seja, chama a função guardada na célula atual — e anda em **serpentina**: nas linhas ímpares anda para leste (`East`), nas pares para oeste (`West`), e nas bordas desce uma linha (`South`). Assim ele cobre a fazenda inteira sem voltar pelo mesmo caminho.

## Por que matriz de funções

Trocar o que cresce em qualquer quadrado é trocar uma letra no desenho, sem tocar na lógica de movimento nem nas funções de cultivo. O mapa da fazenda fica visual, e adicionar um cultivo novo é escrever uma função no mesmo molde e dar um apelido a ela.

## Arquivos

- `MATRIZ.py` — mapa 12×12, volta à origem e loop em serpentina.
- `Function.py` — funções de cultivo (`n`, `cenoura`, `grama`, `arvore`, `abobora`) e o limite de água `aguamx`.
