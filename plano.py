from datetime import date, timedelta

class Plano:
    def __init__(self, valor_plano, data_assinatura, aluno):
        self.__valor_plano = valor_plano
        self.__data_assinatura = data_assinatura
        self.__aluno = aluno
        self.__aluno_pagou = True

    @property
    def valor_plano(self):
        return self.__valor_plano

    @property
    def data_assinatura(self):
        return self.__data_assinatura

    @property
    def aluno_pagou(self):
        venceu = self.__data_assinatura + timedelta(days = 30)
        if venceu > date.today():
            self.__aluno_pagou = True
            Return self.__aluno_pagou
        else:
            self.__aluno_pagou = False
            Return self.__aluno_pagou

    
    def checar_vencimento(self):
        venceu = self.__data_assinatura + timedelta(days = 30)
        if self.__aluno_pagou == True:
            return f"Plano em dia.\nData do próximo pagamento: {venceu}."
        else:
            return f"Plano venceu no dia {venceu}."

    
    
