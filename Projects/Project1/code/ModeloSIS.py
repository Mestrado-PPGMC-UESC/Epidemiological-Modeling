from abc import ABC, abstractmethod


class ModeloSIS(ABC):

    def __init__(self, alpha, beta, gamma, N, S0, I0, passo_tempo, tempo_total):

        # Parâmetros do modelo
        self.alpha = alpha
        self.beta = beta
        self.gamma = gamma

        # População total
        self.N = N

        # Condições iniciais
        self.S0 = S0
        self.I0 = I0

        # Configurações da simulação
        self.h = passo_tempo
        self.tempo_total = tempo_total
        self.numero_passos = int(tempo_total / passo_tempo)

    @abstractmethod
    def simular(self):
        pass