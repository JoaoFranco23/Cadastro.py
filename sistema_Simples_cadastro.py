#criar card de cadastro contendo NOME completo, data de nascimento, documentos de idenetificação, EMAIL, TELEFONE
import re
import tkinter as tk
from idlelib.configdialog import font_sample_text
from idlelib.macosx import addOpenEventSupport
from keyword import kwlist
from lib2to3.fixes.fix_metaclass import fixup_simple_stmt
#from ctypes.macholib.dyld import DEFAULT_LIBRARY_FALLBACK
from lib2to3.pgen2.tokenize import group
from optparse import check_builtin
from os.path import basename
from selectors import SelectSelector
from string import digits
from tabnanny import check
from tkinter import ttk, Checkbutton
from tkinter import Frame
from tkinter import Entry
from tkinter import Label
from webbrowser import register
from wsgiref.validate import validator
from tkinter import filedialog
from tkinter import messagebox
import self
from babel.plural import value_node
from tkcalendar import DateEntry
from datetime import date
from tkinter import ttk, messagebox
#from pydantic import BaseModel
cadastro = tk.Tk()


# noinspection PyTypeChecker
class Application():
    def __init__(self):
        self.email = None
        self.cb1 = None
        self.cb2 = None
        self.cadastro = cadastro
        self.opcao = []
        self.cb1 = tk.BooleanVar
        self.cb2 = tk.BooleanVar
        self.Tela()
        self.Titulo_Nome()
        self.Email()
        self.data()
        self.Check()
        self.Telefone()
        self.Documentos()
        self.Profissão()
        self.Mostrar()
        self.Estado_civil()
        self.Open()
        self.Cep()
        self.Cidade()
        self.Estado()
        self.Entrada()
        self.button_env()
        self.valida()
        cadastro.mainloop()

    def Tela(self):
        self.cadastro.title ("cadastro")
        self.cadastro.geometry ("1000x600")
        self.cadastro.resizable ("FALSE", "FALSE")
        self.cadastro.configure(background="lightblue")
        pass

        #criar um frame card de nome completo, e alinhar o titulo com o frame

    def Titulo_Nome(self):
        titulo = tk.Label (self.cadastro, text="NOME", font=("Arial", 12, "bold"), bg="white", fg="black", bd=0, relief="flat", background="lightblue")
        titulo.grid (row=0, column=0, padx=10, pady=5, sticky="w")

        # Campo de Texto
        self.nomefull = tk.StringVar()
        self.nomefull = tk.ttk.Frame (self.cadastro, relief="groove")
        self.nomefull = tk.Entry (self.cadastro, width=25)
        self.nomefull.grid (row=0, column=0, padx=73, pady=5, sticky="w")

        pass

    def Email(self):
        titulo_email = tk.Label(self.cadastro, text="EMAIL", font=("Arial", 12, "bold"), bg="white", fg="black", bd=0, relief="flat", background="lightblue")
        titulo_email.grid(row=0, column=1, padx=9, pady=5, sticky="w")

        #Data de Nascimento
        self.email = tk.StringVar ( )
        self.email = tk.ttk.Frame(self.cadastro, relief="groove")
        self.email = tk.Entry(self.cadastro, width=25)
        self.email.grid(row=0, column=1, padx=63, pady=5, sticky="w")

        pass

    # Calendário seletor de data de nascimento simples
    def data(self):
        self.datanasc = tk.Label(self.cadastro, text="DATA NASC", background="lightblue", font=("Arial", 12, "bold"))
        self.datanasc.grid(row=1, column=0, padx=10, pady=5, sticky="w")

        #campo Dataentry
        self.nascimento = tk.StringVar()
        self.nascimento = DateEntry(self.cadastro, year=date.today().year, maxdate=date.today(), date_pattern="dd/mm/yyyy")
        self.nascimento.grid(row=1, column=0, padx=110, pady=5, sticky="w")
        pass

    def Check(self):
        self.genero = tk.Label(self.cadastro, text="GEN", font=("Arial", 12, "bold"), bg="white", fg="black", bd=0, relief="flat", background="lightblue")
        self.genero.grid(row=1, column=1, padx=5, pady=5, sticky="w")
        self.btn_masculino = tk.BooleanVar ( )
        self.btn_masculino = tk.Checkbutton (self.cadastro, text="MASCULINO", background="lightblue") #command=lambda: limitar(1)) variable=self.btn_masculino,
        self.btn_masculino.grid (row=1, column=1, padx=40, pady=5, sticky="w")

        self.btn_feminino = tk.BooleanVar ( )
        self.btn_feminino = tk.Checkbutton (self.cadastro, text="FEMININO", background="lightblue") #command=lambda: limitar(1) variable=self.btn_feminino,
        self.btn_feminino.grid (row=1, column=1, padx=137, pady=5, sticky="w")

        #variavel de controle
        if Checkbutton:
            self.btn_masculino = tk.BooleanVar()
            return self.btn_masculino
        else:
            self.btn_feminino = tk.BooleanVar()
            return self.btn_feminino


        pass


    #Documentos CPF e RG
    def Documentos(self):
        titulo_rg = tk.Label (self.cadastro, text="RG", font=("Arial", 12, "bold"), bg="white", fg="black", bd=0, relief="flat", background="lightblue")
        titulo_rg.grid (row=5, column=1, padx=10, pady=10, sticky="w")

        #Campo de Texto para RG
        self.rg = tk.StringVar ( )
        self.rg = tk.Entry(self.cadastro, width=25)
        self.rg.grid(row=5, column=1, padx=50, pady=10, sticky="w")

        #Titulo
        self.titulo_cpf = tk.Label(self.cadastro, text="CPF", font=("Arial", 12, "bold"), bg="white", fg="black", bd=0, relief="flat", background="lightblue")
        self.titulo_cpf.grid(row=5, column=0, padx=9, pady=5, sticky="w")

        #campo de Texto para CPF
        self.cpf = tk.StringVar()
        self.cpf = tk.Entry(self.cadastro, width=25)
        self.cpf.grid(row=5, column=0, padx=46, pady=5, sticky="w")
        pass

    def Telefone(self):
        titulo_tel = tk.Label (self.cadastro, text="Tel", font=("Arial", 12, "bold"), bg="white", fg="black", bd=0, relief="flat", background="lightblue")
        titulo_tel.grid (row=0, column=2, padx=0, pady=5, sticky="w", ipadx=2, ipady=5)

        #card Telefonico
        self.Tel = tk.StringVar()
        self.Tel = tk.Entry(self.cadastro, width=18, font=("Arial", 12)) #textvariable=
        self.Tel.grid(row=0, column=2, padx=30, pady=5, sticky="w")

        pass

    def Profissão(self):
        print(f"Selecione:")

        #Opçoes Lista
        self.vagas_aptidao = tk.StringVar()
        self.vagas_aptidao = [
            "ADMINISTRATIVO",
            "Assistente Administrativo", "Secretária/Recepcionista", "Auxiliar de Escritorio",
            "RH",
            "Analista de RH", "Recrutador", "Assistente de Departamento Pessoal",
            "COMERCIAL / VENDAS",
            "Vendedor Interno / Externo", "Representante Comercial", "Consultor de Vendas",
            "FINANCEIRO / CONTÁBIL",
            "Auxiliar Financeiro", "Analista Contábil",
            "TI",
            "Suporte Técnico", "Desenvolvedor de Software", "Analista de Redes"
        ]


        self.vagas = ttk.Combobox(self.cadastro, values=self.vagas_aptidao, state="readonly", width=25)
        self.vagas.set("FUNÇÃO DE APETIDÃO")
        self.vagas.grid(row=1, column=2, padx=5, pady=5, sticky="w")

        pass
    def Mostrar(self):
        print("selecionar:", self.vagas.get())
        pass

    def Estado_civil(self):
        print(f"Select:")

        self.estado_civil = [
            "Solteiro", "Casado", "Divorciado", "Juntado"
        ]
        self.civil = tk.StringVar ( )
        self.civil = ttk.Combobox(self.cadastro, values=self.estado_civil, state="readonly", width=25)
        self.civil.set("Estado Civil")
        self.civil.grid(row=5, column=2, padx=5, pady=5, sticky="w")

        pass

    def Open(self):
        print(f"Selecione:")
        pass

    #Criar uma validação de numeros

    def Cep(self):
        self.titulo_cep = tk.Label(self.cadastro, text="CEP", font=("Arial", 12, "bold"), background="lightblue")
        self.titulo_cep.grid(row=6, column=0, padx=10, pady=5, sticky="w")

        self.cep_City = tk.StringVar()
        self.cep_City = tk.Entry(self.cadastro, validate="key", width=25)
        self.cep_City.grid(row=6, column=0, padx=50, pady=5, sticky="w")
        pass

    def Cidade(self):
        self.titulo_city = tk.Label (self.cadastro, text="CIDADE", font=("Arial", 12, "bold"), background="lightblue")
        self.titulo_city.grid (row=6, column=1, padx=10, pady=5, sticky="w")

        self.cidade = tk.StringVar()
        self.cidade = tk.Entry(self.cadastro, width=20)
        self.cidade.grid(row=6, column=1, padx=80, pady=5, sticky="w")

        pass

    def Estado(self):
        print (f"Selecione")

        self.estado = [
            "AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES",
            "GO", "MA", "MT", "MS", "MG", "PA", "PB", "PR",
            "PE", "PI", "RJ", "RN", "RS", "RO", "RR", "SC",
            "SP", "SE", "TO"
        ]
        self.estado_br = tk.StringVar()
        self.estado_br = ttk.Combobox (self.cadastro, values=self.estado, state="readonly", width=18)
        self.estado_br.set ("Estado")
        self.estado_br.grid(row=6, column=2, padx=8, pady=5, sticky="w")

        pass

    #Caixa de entrada com listbox
    def Entrada(self):
        self.entr = tk.Entry(self.cadastro, borderwidth=0)
        self.entr.place(x=90, y=200, width=850, height=250)

        self.lista_box = tk.Listbox(self.cadastro, font=("Arial", 12))
        self.lista_box.place(x=90, y=200, width=850, height=250)

        self.coluna_lista = ("NOME", "EMAIL", "TELEFONE", "NASCIMENTO", "GENERO", "APETIDAO", "CPF", "RG", "ESTADO CIVIL", "CEP", "CIDADE", "ESTADO")

        self.lista = ttk.Treeview(self.cadastro, columns=self.coluna_lista, show="headings")
        self.lista.place(x=90, y=200, width=850, height=250)

        self.lista.heading("NOME", text="NOME")
        self.lista.heading("EMAIL", text="EMAIL")
        self.lista.heading("TELEFONE", text="TELEFONE")
        self.lista.heading("NASCIMENTO", text="NASCIMENTO")
        self.lista.heading("GENERO", text="GENERO")
        self.lista.heading("APETIDAO", text="APETIDAO")
        self.lista.heading("CPF", text="CPF")
        self.lista.heading("RG", text="RG")
        self.lista.heading("ESTADO CIVIL", text="ESTADO CIVIL")
        self.lista.heading("CEP", text="CEP")
        self.lista.heading("CIDADE", text="CIDADE")
        self.lista.heading("ESTADO", text="ESTADO")



        #Adicionando uma barra de rolagem vertical
        self.scroll_y = ttk.Scrollbar (self.cadastro, orient="horizontal", command=self.lista.xview)
        self.lista.configure (xscrollcommand=self.scroll_y.set, show="headings", )
        self.scroll_y.place (x=90, y=450, width=850, bordermode="outside")

        #adicionando o scrollbar ao lado direito
        self.scroll_x = ttk.Scrollbar (self.cadastro, orient="vertical", command=self.lista.xview)
        self.lista.configure (xscrollcommand=self.scroll_x.set, show="tree headings")
        self.scroll_x.place (x=940, y=200, height=250)
        pass

    def button_env(self):
        self.btn_env = tk.Button(self.cadastro, text="ENVIAR", bg="white")
        self.btn_env.place(x=460, y=500, width=101, height=30, anchor="center")
        pass

  #  @property
    def valida(self):
        # Validação: checa se todos os campos foram preenchidos
        if  (not self.nomefull.get() or not self.email.get() or not self.nascimento.get() or not self.rg.get() or not self.cpf.get() or not self.Tel.get() or not self.vagas.get() or not self.civil.get() or not self.cep_City.get() or not self.cidade.get() or not self.estado_br.get() or (not self.btn_masculino.get() and not self.btn_feminino.get())):
            messagebox.showwarning("Aviso!", "Prencha todos os campos corretamente!")
            return

        #Determina o genero selecionado
        if self.Check().get():
            self.genero = "Masculino"
            return self.btn_masculino.get()
        else:
            self.genero = "Feminino"
            return self.btn_feminino.get()

        #String com todos os dados
        self.dados = (f"Nome: {self.nomefull.get()} | Email: {self.email.ge} | Data Nascimento:{nascimento} | Documentos: {rg and cpf} | Telefone {Tel} | Emprego: {vagas} | Relacionamento: {civil} | Cep: {cep_City} | Cidade: {cidade} | Estado: {estado_br} | Genero: {btn_masculino or btn_feminino}")
        self.lista_box.insert(tk.END, self.dados)

        #Limpar todos os campos
        for campo in [self.nomefull, self.email, self.nascimento, self.rg, self.cpf, self.Tel, self.vagas, self.civil, self.cep_City, self.cidade, self.estado_br]:
            while campo:
                self.nomeful.delete(0, tk.END)
                self.email.delete (0, tk.END)
                self.nascimento.delete (0, tk.END)
                self.rg.delete (0, tk.END)
                self.cpf.delete (0, tk.END)
                self.Tel.delete (0, tk.END)
                self.vagas.set (0, tk.END)
                self.civil.set(0, tk.END)
                self.cep_City.delete (0, tk.END)
                self.cidade.delete (0, tk.END)
                self.estado_br.delete (0, tk.END)
                self.btn_masculino.set (False)
                self.btn_feminino.set (False)
                
                messagebox.showinfo("Sucesso!", "Cadastro realizado com sucesso!")
                pass











Application()
