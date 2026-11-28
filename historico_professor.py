from historico_abstrato import Historico

class HistoricoProfessor(Historico):
    def gerar_historico(self):
        try:
            frequencia = (self.contador_aulas / self.aulas_realizadas) * 100
        except ZeroDivisionError:
            frequencia = 0.0
            
        return (f"Histórico do Professor: {self.pessoa.nome} \n"
                f"Aulas realizadas: {self.contador_aulas}\n"
                f"Frequência/Aproveitamento: {frequencia:.2f}%")
