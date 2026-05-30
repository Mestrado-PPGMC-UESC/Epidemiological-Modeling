import numpy as np


class ModeloPropagacao:

    def __init__(self, beta, alpha, k, N, I0, S0, R0, passo_tempo, tempo_total):

        self.beta = beta
        self.alpha = alpha
        self.k = k
        self.N = N

        self.I0 = I0
        self.S0 = S0
        self.R0 = R0

        self.h = passo_tempo
        self.tempo_total = tempo_total

    def simular(self):
        raise NotImplementedError("Subclasse deve implementar simular()")