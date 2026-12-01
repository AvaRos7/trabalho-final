from aluno_iniciante import AlunoIniciante
from plano import Plano

class AlunoAvancado(AlunoIniciante):
    def __init__(self, nome, idade, plano):
        super().__init__(nome, idade, plano)
        self.__horarios_marcados = []
        self.__historico = HistoricoAluno()

    @property
    def horarios_marcados(self):
        return self.__horarios_marcados

    def exibir_identificacao(self):
        return super().exibir_identificacao()
        
