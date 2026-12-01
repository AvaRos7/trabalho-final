from abc import ABC, abstractmethod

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

    def adicionar_aula(self):
        self.__aulas_realizadas = self.__aulas_realizadas + 1

    @classmethod
    def adicionar_aula_realizada(cls):
        Historico.__aulas_realizadas += 1
    
    @abstractmethod
    def gerar_historico(self):
        pass
