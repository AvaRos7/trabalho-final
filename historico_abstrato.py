from abc import ABC, abstractmethod
from historico_error import Historico_Error

class Historico(ABC):
    def __init__(self, pessoa):
        self.__pessoa = pessoa
        self.__contador_aulas = 0
        self.__aulas_realizadas = 0
    
    @property
    def pessoa(self):
        return self.__pessoa

    @property
    def contador_aulas(self):
        return self.__contador_aulas

    @property
    def aulas_realizadas(self):
        return self.__aulas_realizadas
    
    def total_aulas(self, total):
        self.__aulas_realizadas = total

    def incrementar_aula(self):
        # Cada vez que o aluno confirma presença ou o professor realiza aula
        self.__contador_aulas += 1

    @abstractmethod
    def gerar_historico(self):
        # as classes filhas (histórico aluno e professor tem sua própria formatação)
        pass
