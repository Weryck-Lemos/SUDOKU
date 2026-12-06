# Sudoku com SAT

Projeto da disciplina **Lógica para Computação**, UFC Campus Quixadá. Professor: **Alexandre Arruda**.

**Equipe:** Weryck Lemos, Maria Eduarda e Patrick de Farias

**Vídeo de apresentação:** https://www.youtube.com/watch?v=U65IDYCluZo

Completa a modelagem iniciada em sala: resolve qualquer sudoku 9×9 traduzindo suas regras para lógica proposicional em FNC e entregando a fórmula ao solver SAT Glucose4 python-sat.

## Como executar

Requer Python 3.8+ e Tkinter. No Linux, o Tkinter pode precisar ser instalado com `sudo apt install python3-tk`.

```bash
pip install -r requirements.txt
python interface.py     # interface gráfica
python sudoku_sat.py    # resolve o sudoku da atividade no terminal
```

`sudoku_sat.py` contém a modelagem e o solver; `interface.py` é a interface em Tkinter, que chama a função `resolver` de `sudoku_sat.py`.

## Modelagem

**Símbolos.** Seguem a nomenclatura da aula, `valor_i_j_Qi_Qj`: `7_1_2_3_2` significa "o 7 está na posição (1,2) do quadrante (3,2)". São 9 valores × 81 células = 729 variáveis, numeradas de 1 a 729 para o solver; o inteiro negativo representa a negação. Por exemplo, `7_1_2_3_2` é a variável 7 × 81 + 1 × 9 + 7 = 583: 7 quadrantes antes, 1 célula antes e o valor 7.

**Restrições (FNC):**

| | Regra | Cláusulas | Qtd. |
|---|---|---|---|
| R1 | Cada célula tem pelo menos um número | `(x₁ ∨ … ∨ x₉)` | 81 |
| R2 | Cada célula tem no máximo um número | `(¬a ∨ ¬b)` por par de valores | 2.916 |
| R3 | Um número não se repete na linha | `(¬a ∨ ¬b)` por par de células | 2.916 |
| R4 | Um número não se repete na coluna | idem | 2.916 |
| R5 | Um número não se repete no quadrante | idem | 2.916 |
| R6 | As pistas são verdadeiras | `(x)` por pista | 30 |

- **"No máximo um"** vem de `¬(a ∧ b) ≡ (¬a ∨ ¬b)` (De Morgan), aplicado a cada um dos C(9,2) = 36 pares. R3, R4 e R5 usam a mesma regra, aplicada a linhas, colunas e quadrantes.
- **"No máximo uma vez" basta:** com 9 células e um número em cada, se nenhum se repete, todos aparecem exatamente uma vez (casa dos pombos).
- R1 a R5 valem para qualquer sudoku; só a R6 depende da entrada. No sudoku da atividade são 11.775 cláusulas.

**Solver.** Se a fórmula é SAT, o Glucose4 devolve um modelo em que exatamente 81 variáveis são verdadeiras, uma por célula. Cada uma é traduzida de volta para o símbolo (`583 → "7_1_2_3_2"`) e forma o tabuleiro resolvido. Se é UNSAT, as pistas se contradizem e o sudoku não tem solução. A função `solucao_valida` confere a resposta sem usar o solver.

## Interface

Digite as pistas (as setas movem o cursor) e clique em Resolver ou tecle Enter. As pistas aparecem em preto, a solução em azul e as pistas repetidas em vermelho.
