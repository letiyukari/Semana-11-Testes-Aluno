# alunoTest.py

import unittest
from mongomock import MongoClient # A biblioteca 'MongoMock' para simular o MongoDB
from aluno import AlunoClass        # Importa a sua classe AlunoClass

class AlunoTest(unittest.TestCase):

    def setUp(self):
        # Configuração do stub (mock)
        self.conexao = MongoClient()  # Cria uma conexão mockada
        # Seleciona um "banco de dados" e uma "coleção" mockada
        self.colecao = self.conexao['test_db']['alunos'] 

    # 1. Método "def test_salvarAluno(self):"
    def test_salvarAluno(self):
        # 1. Crie uma instância da AlunoClass
        aluno = AlunoClass("Júlia", "Santos", 9.5)

        # 2. Chame o método salvar, passando o mock de conexão e coleção
        resultado_salvamento = aluno.salvar(self.conexao, self.colecao)

        # 3. Use assertTrue para verificar se o método retornou sucesso
        self.assertTrue(resultado_salvamento, "O método salvar deve retornar True ao usar o stub.")

        # 4. Verifique se o item foi inserido na coleção mockada
        num_documentos = self.colecao.count_documents({})
        self.assertEqual(num_documentos, 1, "A coleção mockada deve conter exatamente 1 documento após o salvamento.")

if __name__ == '__main__':
    unittest.main()