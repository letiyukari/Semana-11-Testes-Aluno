# aluno.py - ARQUIVO COMPLETO


class AlunoClass:
    # O CONSTRUTOR DEVE ESTAR AQUI para receber os argumentos
    def __init__(self, nome, sobrenome, nota):
        self.nome = nome
        self.sobrenome = sobrenome
        self.nota = nota

    def mostrarAluno(self):
        return 'Aluno: ' + self.nome + ' ' + self.sobrenome + ' - Nota: ' + str(
            self.nota)

    def salvar(self, conexao, colecao):
        # 1. Cria o dicionário com os dados do aluno
        myDict = {
            'nome': self.nome,
            'sobrenome': self.sobrenome,
            'nota': self.nota
        }

        # 2. Persiste o dicionário no banco de dados mockado
        # O método .insert_one() é o padrão para inserir no MongoDB
        result = colecao.insert_one(myDict)

        # 3. Retorna 'verdadeiro ou falso' se o objeto foi salvo com sucesso
        return result.acknowledged
