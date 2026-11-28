from pessoa_abstrato import Pessoa

class Professor(Pessoa):
    def __init__(self, nome, idade, aulas_realizadas):
        super().__init__(nome, idade)
        self.__aulas_realizadas = aulas_realizadas

    def exibir_identificacao(self):
       return super().exibir_identificacao() + f"\nAulas realizadas na academia: {self.__aulas_realizadas}"
        
    def reservar_tatame(self, numero_tatame, horario, limite_vagas):
        if not self.__disponivel: # Ve se o professor está indisponível
            raise Exception(f"Erro: O professor {self.nome} já está indisponível em outro horário!")
        
        novo_tatame = Tatame(self,numero_tatame, horario, limite_vagas)
        self.__disponivel = False #marca que o professor está indiponível
        
        return novo_tatame
