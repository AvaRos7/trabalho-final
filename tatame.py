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

    def confirmar_presenca(self, aluno):
        # 1. Ve se o tatame foi reservado por um professor
        if not self.__reservado:
            raise Tatame_Error("Este tatame ainda não foi reservado por um professor.")
        
        # 2. teste do limite de vagas
        if len(self.__alunos_presentes) >= self.__limite_vagas:
            raise Tatame_Error("Todas as vagas para este tatame já foram preenchidas.")
        
        # 3. Ve se o aluno já marcou presença em outro horário
        if not aluno.disponivel:
            raise Tatame_Error(f"O aluno {aluno.nome} já confirmou presença em outra aula neste horário!")
        
        # 4. Verifica se a o plano ta em dia
        if not aluno.plano.aluno_pagou:
            raise Tatame_Error(f"O plano do aluno {aluno.nome} está vencido ou com pagamento pendente.")
        
        # else: adiciona, ocupa o aluno e coloca no histórico
        self.__alunos_presentes.append(aluno)
        aluno.ocupar_aluno()
        aluno.historico.incrementar_aula()
        
        return f"{aluno.nome}: sua presença foi confirmada no aula do Tatame {self.__numero}"
