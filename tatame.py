# class Tatame:
#     def __init__(self, nome, horarios_disponiveis, professor):
from tatame_error import Tatame_Error
class Tatame:
    def __init__(self, numero, horario, limite_vagas, professor=None):
        self.__numero = numero
        self.__horario = horario
        self.__limite_vagas = limite_vagas
        self.__professor = professor 
        self.__reservado = False
        self.__alunos_presentes = []

    @property
    def numero(self):
        return self.__numero

    @property
    def horario(self):
        return self.__horario

    @property
    def limite_vagas(self):
        return self.__limite_vagas

    @property
    def professor(self):
        return self.__professor

    @property
    def reservado(self):
        return self.__reservado

    @property
    def alunos_presentes(self):
        return self.__alunos_presentes

    def adicionar_aluno(self, aluno):
        if not self.__reservado: #se um tamame estiver livre
            raise Tatame_Error("Erro: O tatame ainda não foi reservado por um professor.")
        
        if len(self.__alunos_presentes) >= self.__limite_vagas:
            raise Tatame_Error("Erro tatame cheio: Todas as vagas para este tatame já foram preenchidas.")
        
        self.__alunos_presentes.append(aluno)
        
        
