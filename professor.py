from pessoa_abstrato import Pessoa
from tatame import Tatame

class Professor(Pessoa):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)
        self.__aulas_realizadas = 0
        self.__disponivel = True
    def exibir_identificacao(self):
       return super().exibir_identificacao() + f"\nAulas realizadas na academia: {self.__aulas_realizadas}"
