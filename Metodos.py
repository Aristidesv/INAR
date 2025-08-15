import pandas as pd
import os

class Livro:
    def __init__(self, titulo, autor, genero, edicao, editora, ano_publicacao):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.edicao = edicao
        self.editora = editora
        self.ano_publicacao = ano_publicacao

    def __str__(self):
        return f"Titulo: {self.titulo} - Autor: {self.autor} - Genero: {self.genero} - Edicao: {self.edicao} - Editora: {self.editora} - Ano: {self.ano_publicacao}"

class Biblioteca:
    def __init__(self, bloco, partileira, livro: Livro):
        self.bloco = bloco
        self.partileira = partileira
        self.livro = livro

    def __str__(self):
        return f"Bloco: {self.bloco} | Partileira: {self.partileira} | {self.livro}"

class Gerenciar:
    armazenamento = "Livro.csv"

    def __init__(self):
        self.lista = []
        self.carregar_csv()

    def salvar_csv(self):
        dados = []
        for b in self.lista:
            dados.append([
                b.livro.titulo,
                b.livro.autor,
                b.livro.genero,
                b.livro.edicao,
                b.livro.editora,
                b.livro.ano_publicacao,
                b.bloco,
                b.partileira
            ])
        df = pd.DataFrame(dados, columns=["Titulo", "Autor", "Genero", "Edicao", "Editora", "Ano", "Bloco", "Partileira"])
        df.to_csv(self.armazenamento, index=False, encoding="utf-8")

    def carregar_csv(self):
        if os.path.exists(self.armazenamento):
            df = pd.read_csv(self.armazenamento, encoding="utf-8")
            for _, row in df.iterrows():
                livro = Livro(row["Titulo"], row["Autor"], row["Genero"], row["Edicao"], row["Editora"], row["Ano"])
                biblioteca = Biblioteca(row["Bloco"], row["Partileira"], livro)
                self.lista.append(biblioteca)

    def adicionar(self):
        titulo = input("Digite o titulo do livro: ")
        autor = input("Digite o nome do autor: ")
        genero = input("Digite o genero: ")
        edicao = input("Digite a edicao: ")
        editora = input("Digite a editora: ")
        ano_publicacao = input("Digite o ano: ")
        bloco = input("Digite o bloco: ")
        partileira = input("Digite o numero da partileira: ")

        livro = Livro(titulo, autor, genero, edicao, editora, ano_publicacao)
        biblioteca = Biblioteca(bloco, partileira, livro)
        self.lista.append(biblioteca)
        self.salvar_csv()
        print("Livro adicionado na biblioteca!\n")

    def listar(self):
        if not self.lista:
            print("Biblioteca vazia...\n")
            return
        for i, list in enumerate(self.lista, start=1):
            print(f"{i}: {list}")

    def atualizar(self):
        if not self.lista:
            print("Biblioteca vazia...")
            return

        self.listar()
        indice = int(input("Digite o numero do livro que deseja atualizar: "))
        if indice < 1 or indice > len(self.lista):
            print("Livro nao encontrado...")
            return

        list = self.lista[indice - 1]

        print("Deixe em branco para manter o valor atual.")
        titulo = input(f"Novo título ({list.livro.titulo}): ") or list.livro.titulo
        autor = input(f"Novo autor ({list.livro.autor}): ") or list.livro.autor
        genero = input(f"Novo genero ({list.livro.genero}): ") or list.livro.genero
        edicao = input(f"Nova edicao ({list.livro.edicao}): ") or list.livro.edicao
        editora = input(f"Nova editora ({list.livro.editora}): ") or list.livro.editora
        ano_publicacao = input(f"Novo ano ({list.livro.ano_publicacao}): ") or list.livro.ano_publicacao
        bloco = input(f"Novo bloco ({list.bloco}): ") or list.bloco
        partileira = input(f"Nova partileira ({list.partileira}): ") or list.partileira

        list.livro.titulo = titulo
        list.livro.autor = autor
        list.livro.genero = genero
        list.livro.edicao = edicao
        list.livro.editora = editora
        list.livro.ano_publicacao = ano_publicacao
        list.bloco = bloco
        list.partileira = partileira

        self.salvar_csv()
        print("\nLivro atualizado com sucesso!\n")

    def eliminar_Livro(self):
        if not self.lista:
            print("Biblioteca vazia...\n")
            return

        self.listar()
        indice = int(input("Digite o numero do livro que deseja remover: "))
        if 1 <= indice <= len(self.lista):
            removido = self.lista.pop(indice - 1)
            self.salvar_csv()
            print(f" livro '{removido.livro.titulo}' de {removido.livro.autor} foi removido.")
        else:
            print("Numero fora do intervalo.\n")