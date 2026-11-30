from tatame_error import TatameError
class Tatame:
    def __init__(self, nome, horarios, limite_vagas):
        self.__nome = nome
        self.__horarios = horarios
        self.__limite_vagas = limite_vagas
        self.__reservas = [
            [horarios, None, []] for horarios in self.__horarios
        ] 

    @property
    def nome(self):
        return self.__nome

    @property
    def horarios(self):
        return self.__horarios

    @property
    def limite_vagas(self):
        return self.__limite_vagas

    @property
    def reservas(self):
        return self.__reservas

    self.__contador_aulas = 0
        self.__aulas_realizadas = 0

    def reservar(self, professor, horario):
        if horario not in self.__horarios:
            raise TatameError("O tatame não está disponível para reservas neste horário!")
        for reserva in self.__reservas:
            if reserva[0] == horario:
                if reserva[1] == None:
                    reserva[1] = professor
                    Historico.contador_aulas() = Historico.contador_aulas() + 1
                    HistoricoProfessor.aulas_realizadas() = HistoricoProfessor.aulas_realizadas() + 1
                    return f"{horario}:00 reservado para o professor {professor}."
                else:
                    raise TatameError(f"Tatame {self.__nome} já foi reservado por {reserva[1]}.")

    def cancelar_reserva(self, professor, horario):
        if horario not in self.__horarios:
            raise TatameError("O tatame não funciona no horário informado!")
        for reserva in self.__reservas:
            if reserva[0] == horario:
                if reserva[1] == professor:
                    reserva[1] = None
                    Historico.contador_aulas() = Historico.contador_aulas() - 1
                    HistoricoProfessor.aulas_realizadas() = HistoricoProfessor.aulas_realizadas() - 1
                    return "Reserva cancelada!"
                else:
                    raise TatameError(f"Tatame NÃO reservado por {professor}!")
                    
    def confirmar_presenca(self, aluno, horario):
        if Plano.aluno_pagou() == True:
            if horario in aluno.horarios_marcados():
                raise Exception("Você já possui uma aula neste horário!")
            if horario not in self.__horarios:
                raise Exception (f"Não existe aula no tatame {self.__nome} neste horário!")
            for reserva in self.__reservas:
                if reserva[0] == horario:
                    if reserva[1] == None:
                        raise Exception("Este horário ainda não possui professor!")
                    if len(reserva[2]) >= self.__limite_vagas:
                        raise Exception("Não há vagas mais disponíveis para esse horário!")
                    reserva[2].append(aluno)
                    aluno.horarios_marcados.append(reserva[0])
                    HistoricoAluno.aulas_realizadas() = HistoricoAluno.aulas_realizadas() + 1
                    return "Presença confirmada!"
        else:
            return "A opção de confirmar presença é inválida pois sua assinatura NÃO está em dia"
