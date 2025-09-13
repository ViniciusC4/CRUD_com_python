from tkinter import *

class Gui:
    """Classe da Interface - Layout mais bonito e centralizado"""
    
    def __init__(self):
        self.window = Tk()
        self.window.wm_title("PYSQL versão 1.0")
        self.window.geometry("800x400")  # tamanho da janela
        self.window.resizable(False, False)

        # Variáveis
        self.txtNome = StringVar()
        self.txtSobrenome = StringVar()
        self.txtEmail = StringVar()
        self.txtCpf = StringVar()

        # Frames para organizar layout
        self.frameForm = Frame(self.window, padx=10, pady=10)
        self.frameForm.pack(side=LEFT, fill=Y)

        self.frameList = Frame(self.window, padx=10, pady=10)
        self.frameList.pack(side=RIGHT, fill=BOTH, expand=True)

        # Labels e Entrys
        Label(self.frameForm, text="Nome").grid(row=0, column=0, sticky="W", pady=5)
        self.entNome = Entry(self.frameForm, textvariable=self.txtNome, width=30)
        self.entNome.grid(row=0, column=1, pady=5)

        Label(self.frameForm, text="Sobrenome").grid(row=1, column=0, sticky="W", pady=5)
        self.entSobrenome = Entry(self.frameForm, textvariable=self.txtSobrenome, width=30)
        self.entSobrenome.grid(row=1, column=1, pady=5)

        Label(self.frameForm, text="Email").grid(row=2, column=0, sticky="W", pady=5)
        self.entEmail = Entry(self.frameForm, textvariable=self.txtEmail, width=30)
        self.entEmail.grid(row=2, column=1, pady=5)

        Label(self.frameForm, text="CPF").grid(row=3, column=0, sticky="W", pady=5)
        self.entCPF = Entry(self.frameForm, textvariable=self.txtCpf, width=30)
        self.entCPF.grid(row=3, column=1, pady=5)

        # Botões
        self.btnViewAll = Button(self.frameForm, text="Ver todos", width=25)
        self.btnViewAll.grid(row=4, column=0, columnspan=2, pady=5)

        self.btnBuscar = Button(self.frameForm, text="Buscar", width=25)
        self.btnBuscar.grid(row=5, column=0, columnspan=2, pady=5)

        self.btnInserir = Button(self.frameForm, text="Inserir", width=25)
        self.btnInserir.grid(row=6, column=0, columnspan=2, pady=5)

        self.btnUpdate = Button(self.frameForm, text="Atualizar Selecionados", width=25)
        self.btnUpdate.grid(row=7, column=0, columnspan=2, pady=5)

        self.btnDel = Button(self.frameForm, text="Deletar Selecionados", width=25)
        self.btnDel.grid(row=8, column=0, columnspan=2, pady=5)

        self.btnClose = Button(self.frameForm, text="Fechar", width=25, command=self.window.destroy)
        self.btnClose.grid(row=9, column=0, columnspan=2, pady=5)

        # Listbox + Scrollbar
        self.listClientes = Listbox(self.frameList, width=60)
        self.scrollClientes = Scrollbar(self.frameList, orient=VERTICAL)
        self.listClientes.config(yscrollcommand=self.scrollClientes.set)
        self.scrollClientes.config(command=self.listClientes.yview)

        self.listClientes.pack(side=LEFT, fill=BOTH, expand=True)
        self.scrollClientes.pack(side=RIGHT, fill=Y)

    def run(self):
        self.window.mainloop()
