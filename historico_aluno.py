from historico_abstrato import Historico
class HistoricoAluno(Historico):
    def gerar_historico(self):
        try:
            frequencia = (self.contador_aulas / self.aulas_realizadas) * 100
        except ZeroDivisionError:
            frequencia = 0.0
            
        return (f"   Histórico do Aluno: {self.pessoa.nome}   \n"
                f"Aulas frequentadas: {self.contador_aulas}\n"
                f"Frequência: {frequencia:.2f}%")
