from pessoa_abstrato import Pessoa
from plano import Plano

class AlunoIniciante(Pessoa):
    def __init__(self, nome, idade, plano):
        super().__init__(nome, idade)
        self.__plano = plano
        self.__horarios_marcados = []
        self.__historico = HistoricoAluno()

     @property
    def horarios_marcados(self):
        return self.__horarios_marcados

    def exibir_identificacao(self):
        return super().exibir_identificacao() + f"Plano: {self.__plano}"
