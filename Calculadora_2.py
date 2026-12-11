import tkinter as tk
from tkinter import messagebox

class CalculadoraMenu:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Calculadora com Menu")
        self.janela.geometry("400x500")
        self.janela.resizable(False, False)
        
        # Histórico de operações
        self.historico = []
        
        self.criar_menu()
        self.criar_interface()
    
    def criar_menu(self):
        barra_menu = tk.Menu(self.janela)
        self.janela.config(menu=barra_menu)
        
        # Menu Arquivo
        menu_arquivo = tk.Menu(barra_menu, tearoff=0)
        menu_arquivo.add_command(label="Limpar tudo", command=self.limpar)
        menu_arquivo.add_separator()
        menu_arquivo.add_command(label="Sair", command=self.janela.quit)
        barra_menu.add_cascade(label="Arquivo", menu=menu_arquivo)
        
        # Menu Operações
        menu_ops = tk.Menu(barra_menu, tearoff=0)
        menu_ops.add_command(label="Somar (+)", command=lambda: self.inserir("+"))
        menu_ops.add_command(label="Subtrair (-)", command=lambda: self.inserir("-"))
        menu_ops.add_command(label="Multiplicar (×)", command=lambda: self.inserir("*"))
        menu_ops.add_command(label="Dividir (÷)", command=lambda: self.inserir("/"))
        menu_ops.add_separator()
        menu_ops.add_command(label="Potência (^)", command=lambda: self.inserir("**"))
        menu_ops.add_command(label="Resto (%)", command=lambda: self.inserir("%"))
        barra_menu.add_cascade(label="Operações", menu=menu_ops)
        
        # Menu Funções
        menu_func = tk.Menu(barra_menu, tearoff=0)
        menu_func.add_command(label="Raiz quadrada", command=self.raiz_quadrada)
        menu_func.add_command(label="1 / x", command=self.inverso)
        menu_func.add_command(label="+/-", command=self.inverter_sinal)
        barra_menu.add_cascade(label="Funções", menu=menu_func)
        
        # Menu Histórico
        menu_hist = tk.Menu(barra_menu, tearoff=0)
        menu_hist.add_command(label="Ver histórico", command=self.mostrar_historico)
        menu_hist.add_command(label="Limpar histórico", command=self.limpar_historico)
        barra_menu.add_cascade(label="Histórico", menu=menu_hist)
        
        # Menu Ajuda
        menu_ajuda = tk.Menu(barra_menu, tearoff=0)
        menu_ajuda.add_command(label="Como usar", command=self.como_usar)
        menu_ajuda.add_command(label="Sobre", command=self.sobre)
        barra_menu.add_cascade(label="Ajuda", menu=menu_ajuda)
    
    def criar_interface(self):
        # Display
        self.display = tk.Entry(
            self.janela,
            font=("Consolas", 24),
            justify="right",
            bd=10,
            insertwidth=2,
            bg="#f0f0f0"
        )
        self.display.pack(fill="x", padx=10, pady=10)
        self.display.focus()
        
        # Frame dos botões
        frame_botoes = tk.Frame(self.janela)
        frame_botoes.pack(padx=10, pady=5)
        
        # Layout dos botões
        botoes = [
            ["C", "⌫", "(", ")"],
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "=", "+"]
        ]
        
        for linha in botoes:
            frame_linha = tk.Frame(frame_botoes)
            frame_linha.pack()
            for texto in linha:
                cor = "#fb0505" if texto in ["C", "⌫"] else "#4ecdc4" if texto == "=" else "#95a5a6"
                btn = tk.Button(
                    frame_linha,
                    text=texto,
                    font=("Arial", 16, "bold"),
                    width=5,
                    height=2,
                    bg=cor,
                    fg="white" if texto in ["C", "⌫", "="] else "black",
                    command=lambda t=texto: self.clique_botao(t)
                )
                btn.pack(side="left", padx=2, pady=2)
        
        # Label do resultado
        self.label_resultado = tk.Label(
            self.janela,
            text="Resultado: ",
            font=("Arial", 14),
            fg="#2c3e50"
        )
        self.label_resultado.pack(pady=10)
    
    def clique_botao(self, valor):
        if valor == "C":
            self.limpar()
        elif valor == "⌫":
            atual = self.display.get()
            self.display.delete(0, tk.END)
            self.display.insert(0, atual[:-1])
        elif valor == "=":
            self.calcular()
        else:
            self.inserir(valor)
    
    def inserir(self, valor):
        self.display.insert(tk.END, valor)
    
    def limpar(self):
        self.display.delete(0, tk.END)
        self.label_resultado.config(text="Resultado: ")
    
    def calcular(self):
        try:
            expressao = self.display.get()
            if not expressao:
                return
            
            # Substitui ÷ e × se o usuário colar texto
            expressao = expressao.replace("×", "*").replace("÷", "/")
            
            resultado = eval(expressao)
            
            # Salva no histórico
            self.historico.append(f"{expressao} = {resultado}")
            
            self.label_resultado.config(text=f"Resultado: {resultado}")
            self.display.delete(0, tk.END)
            self.display.insert(0, str(resultado))
            
        except ZeroDivisionError:
            messagebox.showerror("Erro", "Não é possível dividir por zero!")
            self.display.delete(0, tk.END)
        except Exception:
            messagebox.showerror("Erro", "Expressão inválida!")
            self.display.delete(0, tk.END)
    
    def raiz_quadrada(self):
        try:
            valor = float(self.display.get())
            resultado = valor ** 0.5
            self.historico.append(f"√{valor} = {resultado}")
            self.label_resultado.config(text=f"Resultado: {resultado}")
            self.display.delete(0, tk.END)
            self.display.insert(0, str(resultado))
        except ValueError:
            messagebox.showerror("Erro", "Digite um número válido!")
    
    def inverso(self):
        try:
            valor = float(self.display.get())
            if valor == 0:
                messagebox.showerror("Erro", "Não existe divisão por zero!")
                return
            resultado = 1 / valor
            self.historico.append(f"1/{valor} = {resultado}")
            self.label_resultado.config(text=f"Resultado: {resultado}")
            self.display.delete(0, tk.END)
            self.display.insert(0, str(resultado))
        except ValueError:
            messagebox.showerror("Erro", "Digite um número válido!")
    
    def inverter_sinal(self):
        try:
            valor = float(self.display.get())
            resultado = -valor
            self.display.delete(0, tk.END)
            self.display.insert(0, str(resultado))
        except ValueError:
            pass
    
    def mostrar_historico(self):
        if not self.historico:
            messagebox.showinfo("Histórico", "Nenhuma operação realizada ainda.")
            return
        
        texto = "\n".join(self.historico[-10:])  # últimas 10 operações
        messagebox.showinfo("Histórico", texto)
    
    def limpar_historico(self):
        self.historico.clear()
        messagebox.showinfo("Histórico", "Histórico limpo!")
    
    def como_usar(self):
        ajuda = """Como usar:
        
1. Digite números pelos botões ou teclado
2. Use o menu Operações para inserir operadores
3. Pressione = ou Enter para calcular
4. Use C para limpar e ⌫ para apagar o último caractere
5. O histórico guarda suas últimas operações"""
        messagebox.showinfo("Como usar", ajuda)
    
    def sobre(self):
        messagebox.showinfo("Sobre", "Calculadora com Menu\nVersão 1.0\nFeita com Python e tkinter")


if __name__ == "__main__":
    janela = tk.Tk()
    app = CalculadoraMenu(janela)
    janela.mainloop()