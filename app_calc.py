import tkinter as tk


# variavel que ira receber a expressao numerica
expression = ""

# funcao para adiciona os valores a expressao
def add_to_expression(value):
    global expression
    expression += str(value) #expression recebe value como string
    input_text.set(expression)

# funcao para limpar a expressão
def clear_expression():
    global expression
    expression = ""
    input_text.set("")

# apaga o ultimo caracter
def backspace():
    global expression
    expression = expression[:-1]
    input_text.set(expression)

# avaliando expressao e calculando resultado
def calculate():
    # eval executa o codigo python. usar sempre em local controlado, nunca em entradas nao confiaveis em producao
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = result
    except Exception:
        input_text.set("Erro")
        expression = ""

# config janela principal
root = tk.Tk()
root.title("Calculadora")


# definindo variavel para entrada de texto
input_text = tk.StringVar()

# campo de entrada de expressao/resultado
input_fiedl = tk.Entry(root, 
                       textvariable=input_text, 
                       font=('Arial', 20), 
                       bd=8, 
                       insertwidth=2, 
                       width=14,
                       justify='right'
                       )
input_fiedl.grid(row=0, column=0, columnspan=4, padx=10,pady=10)

# def os botoes: label, linha, coluna

buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
]

# Cria os botões do grid. Repare no lambda com t=text para evitar captura tardia
for (text, row, col) in buttons:
    if text == '=':
        btn = tk.Button(root, text=text, command=calculate, height=2, width=5, font=('Arial', 18))
    else:
        # lambda t=text -> garante que cada botão "capture" seu próprio texto
        btn = tk.Button(root, text=text, command=lambda t=text: add_to_expression(t),
                        height=2, width=5, font=('Arial', 18))
    btn.grid(row=row, column=col, padx=5, pady=5)


# Botões extras: limpar e apagar (backspace)
clear_btn = tk.Button(root, text='C', command=clear_expression, height=2, width=5, font=('Arial', 18))
clear_btn.grid(row=5, column=0, padx=5, pady=5)

back_btn = tk.Button(root, text='⌫', command=backspace, height=2, width=5, font=('Arial', 18))
back_btn.grid(row=5, column=1, padx=5, pady=5)

# Botão para fechar (opcional)
exit_btn = tk.Button(root, text='Sair', command=root.destroy, height=2, width=11, font=('Arial', 18))
exit_btn.grid(row=5, column=2, columnspan=2, padx=5, pady=5)

# Inicia o loop principal da interface
root.mainloop()