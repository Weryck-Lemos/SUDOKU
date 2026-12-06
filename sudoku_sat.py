from itertools import combinations, product
from pysat.solvers import Glucose4

N = range(1, 10) 
T = range(1, 4)

SUDOKU_ATIVIDADE = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

simbolos = [f"{v}_{i}_{j}_{Qi}_{Qj}" for Qi, Qj, i, j, v in product(T, T, T, T, N)]
mapping_to_int = {s: n for n, s in enumerate(simbolos, start=1)}
mapping_from_int = dict(enumerate(simbolos, start=1))

def var(valor, linha, coluna):
    Qi, i = divmod(linha - 1, 3) 
    Qj, j = divmod(coluna - 1, 3) 
    return mapping_to_int[f"{valor}_{i + 1}_{j + 1}_{Qi + 1}_{Qj + 1}"]

CELULAS = list(product(N, N))
LINHAS = [[(l, c) for c in N] for l in N]
COLUNAS = [[(l, c) for l in N] for c in N]
QUADRANTES = [[(3 * Qi + i, 3 * Qj + j) for i in T for j in T] for Qi in range(3) for Qj in range(3)]


def no_maximo_um(literais):
    return [[-a, -b] for a, b in combinations(literais, 2)]


def cada_numero_no_maximo_uma_vez(grupos):
    return [cl for g in grupos for v in N for cl in no_maximo_um([var(v, l, c) for l, c in g])]


R1 = [[var(v, l, c) for v in N] for l, c in CELULAS]
R2 = [cl for l, c in CELULAS for cl in no_maximo_um([var(v, l, c) for v in N])]
R3 = cada_numero_no_maximo_uma_vez(LINHAS)
R4 = cada_numero_no_maximo_uma_vez(COLUNAS)
R5 = cada_numero_no_maximo_uma_vez(QUADRANTES)
REGRAS = R1 + R2 + R3 + R4 + R5


def restricao_pistas(tabuleiro):
    return [[var(tabuleiro[l - 1][c - 1], l, c)] for l, c in CELULAS if tabuleiro[l - 1][c - 1]]


def resolver(tabuleiro):
    if len(tabuleiro) != 9 or any(len(linha) != 9 or any(v not in range(10) for v in linha)
        for linha in tabuleiro):
        raise ValueError("O tabuleiro deve ser 9x9 com valores de 0 a 9.")

    formula = REGRAS + restricao_pistas(tabuleiro)
    with Glucose4(bootstrap_with=formula) as solver:
        modelo = solver.get_model() if solver.solve() else None

    solucao = None
    if modelo:
        solucao = [[0] * 9 for _ in N]
        for literal in filter(lambda x: x > 0, modelo):
            v, i, j, Qi, Qj = map(int, mapping_from_int[literal].split("_"))
            solucao[3 * (Qi - 1) + i - 1][3 * (Qj - 1) + j - 1] = v

    return {"solucao": solucao, "variaveis": len(mapping_to_int), "clausulas": len(formula)}


def solucao_valida(s):
    """Conferência independente do solver: toda linha, coluna e quadrante contém 1..9."""
    return all({s[l - 1][c - 1] for l, c in g} == set(N) for g in LINHAS + COLUNAS + QUADRANTES)


def imprimir(t):
    for l, linha in enumerate(t):
        if l in (3, 6):
            print("------+-------+------")
        print(" | ".join(" ".join(str(v) if v else "." for v in linha[k:k + 3]) for k in (0, 3, 6)))


if __name__ == "__main__":
    print("Sudoku de entrada:")
    imprimir(SUDOKU_ATIVIDADE)
    r = resolver(SUDOKU_ATIVIDADE)
    print(f"\nVariáveis: {r['variaveis']} | Cláusulas: {r['clausulas']}")
    if r["solucao"] is None:
        print("\nINSATISFAZÍVEL: o sudoku não tem solução.")
    else:
        print("\nSolução:")
        imprimir(r["solucao"])
        print("\nsolução válida:", solucao_valida(r["solucao"]))
