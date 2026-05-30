import numpy as np

from ModeloPropagacao import ModeloPropagacao


class ModeloPropagacaoLinearizado(ModeloPropagacao):

    def __init__(self, beta, alpha, k, N, I0, S0, R0, passo_tempo, tempo_total, I_eq, R_eq):

        super().__init__(
            beta=beta,
            alpha=alpha,
            k=k,
            N=N,
            I0=I0,
            S0=S0,
            R0=R0,
            passo_tempo=passo_tempo,
            tempo_total=tempo_total
        )

        self.I_eq = I_eq
        self.R_eq = R_eq

    def calcular_matriz_A(self):

        A = np.array([
            [0.0, -self.beta * self.k * self.I_eq, 0.0],
            [0.0, self.beta * self.k * self.I_eq - self.alpha * self.R_eq, 0.0],
            [0.0, self.alpha * self.R_eq, 0.0]
        ])

        return A

    def simular(self):

        t = np.arange(0, self.tempo_total + self.h, self.h)

        z = np.zeros((len(t), 3))

        x_eq = np.array([self.I_eq, 0.0, self.R_eq])
        x0 = np.array([self.I0, self.S0, self.R0])

        z[0] = x0 - x_eq

        A = self.calcular_matriz_A()
        F = np.eye(3) + self.h * A

        for i in range(len(t) - 1):
            z[i + 1] = F @ z[i]

        I = x_eq[0] + z[:, 0]
        S = x_eq[1] + z[:, 1]
        R = x_eq[2] + z[:, 2]

        return t, I, S, R