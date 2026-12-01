from historico_abstrato import Historico

class HistoricoAluno(Historico):
    def __init__(self):
        super().__init__()

    def gerar_historico(self):
        try:
            frequencia = (self.contador_aulas / self.aulas_realizadas) * 100
        except ZeroDivisionError:
            frequencia = 0.0
        return (f"Histórico do Aluno: {self.pessoa.nome}\nAulas frequentadas: {self.contador_aulas}\nFrequência: {frequencia:.2f}%")
