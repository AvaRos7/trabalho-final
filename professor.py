from pessoa_abstrato import Pessoa
from tatame import Tatame

class Professor(Pessoa):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)
        self.__aulas_realizadas = 0
        self.__disponivel = True
    def exibir_identificacao(self):
       return super().exibir_identificacao() + f"\nAulas realizadas na academia: {self.__aulas_realizadas}"

    def reservar_tatame(self, numero_tatame, horario, limite_vagas):
        if self.__disponivel == False:
            raise Exception(f"O professor {self.__nome} já marcou aula em outro horário!")
        else:
            


            
            #novo_tatame = Tatame(self,numero_tatame, horario, limite_vagas)
            #self.__disponivel = False #marca que o professor está indiponível
            #self.__aulas_realizadas = self.__aulas_realizadas + 1
            #return novo_tatame
