import time
import tkinter as tk

from sudoku_sat import SUDOKU_ATIVIDADE, resolver


SETAS = {"Up": (-1, 0), "Down": (1, 0), "Left": (0, -1), "Right": (0, 1)}


def escrever(i, j, valor, cor="#000000"):
    celulas[i][j].delete(0, "end")
    celulas[i][j].insert(0, str(valor) if valor else "")
    celulas[i][j].config(fg=cor)


def limpar():
    for linha in celulas:
        for e in linha:
            e.config(bg="#FFFFFF")


def tecla(evento, l, c):
    if evento.keysym in SETAS:
        dl, dc = SETAS[evento.keysym]
        celulas[(l + dl) % 9][(c + dc) % 9].focus_set()
    elif evento.char and evento.char in "123456789":
        escrever(l, c, evento.char)
        limpar()
    elif evento.keysym in ("BackSpace", "Delete", "space", "0"):
        escrever(l, c, 0)
        limpar()
    elif evento.keysym in ("Tab", "ISO_Left_Tab", "Return"):
        return None  
    return "break"


def pistas():
    return [[int(e.get()) if e.get() and e.cget("fg") == "#000000" else 0 for e in linha]
            for linha in celulas]


def repetida(t, l, c):
    return any(t[a][b] == t[l][c] and (a, b) != (l, c)
               and (a == l or b == c or (a // 3, b // 3) == (l // 3, c // 3))
               for a in range(9) for b in range(9))


def carregar(tabuleiro):
    limpar()
    for l in range(9):
        for c in range(9):
            escrever(l, c, tabuleiro[l][c])
    status.config(text="Digite as pistas e clique em Resolver.", fg="#000000")


def limpar_solucao():
    for l in range(9):
        for c in range(9):
            if celulas[l][c].cget("fg") == "#1f5fbf":
                escrever(l, c, 0)


def resolver_tela():
    limpar_solucao()
    limpar()
    t = pistas()
    for l in range(9):
        for c in range(9):
            if t[l][c] and repetida(t, l, c):
                celulas[l][c].config(bg="#f8d0cc")

    inicio = time.perf_counter()
    r = resolver(t)
    info = f"{r['variaveis']} variáveis · {r['clausulas']} cláusulas · {(time.perf_counter() - inicio) * 1000:.0f} ms"

    if r["solucao"] is None:
        status.config(text=f"INSATISFAZÍVEL {info}", fg="#b3261e")
        return
    for l in range(9):
        for c in range(9):
            if not t[l][c]:
                escrever(l, c, r["solucao"][l][c], "#1f5fbf")
    status.config(text=f"SATISFAZÍVEL {info}", fg="#2e7d32")




root = tk.Tk()
root.title("Sudoku SAT · Lógica para Computação")
root.resizable(False, False)
root.bind("<Return>", lambda _: resolver_tela())

grade = tk.Frame(root, bg="#000000")
grade.pack(padx=20, pady=20)
celulas = [[None] * 9 for _ in range(9)]
for l in range(9):
    for c in range(9):
        e = tk.Entry(grade, width=2, justify="center", font=("Helvetica", 22), relief="flat", bg="#FFFFFF")
        e.grid(row=l, column=c, ipady=6,
            padx=(3 if c % 3 == 0 else 1, 3 if c == 8 else 0),
            pady=(3 if l % 3 == 0 else 1, 3 if l == 8 else 0))
        e.bind("<Key>", lambda evento, l=l, c=c: tecla(evento, l, c))
        celulas[l][c] = e

botoes = tk.Frame(root)
botoes.pack()
for texto, comando in [("Resolver", resolver_tela),
                    ("Exemplo da atividade", lambda: carregar(SUDOKU_ATIVIDADE)),
                    ("Limpar solução", limpar_solucao),
                    ("Limpar tudo", lambda: carregar([[0] * 9] * 9))]:
    tk.Button(botoes, text=texto, command=comando).pack(side="left", padx=4)

status = tk.Label(root)
status.pack(pady=12)

carregar(SUDOKU_ATIVIDADE)
celulas[0][0].focus_set()
root.mainloop()
