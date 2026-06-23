import numpy as np

from ModeloSEIR import ModeloSEIR


class ModeloSEIRLinearizado(ModeloSEIR):

    def __init__(self, gamma, mu, alpha, epsilon, delta, sigma, N, S0, E0, I0, R0,
                 passo_tempo, tempo_total, S_eq, E_eq, I_eq, R_eq):

        super().__init__(
            gamma=gamma,
            mu=mu,
            alpha=alpha,
            epsilon=epsilon,
            delta=delta,
            sigma=sigma,
            N=N,
            S0=S0,
            E0=E0,
            I0=I0,
            R0=R0,
            passo_tempo=passo_tempo,
            tempo_total=tempo_total
        )

        # Ponto de equilíbrio usado na linearização
        self.S_eq = S_eq
        self.E_eq = E_eq
        self.I_eq = I_eq
        self.R_eq = R_eq

    def calcular_matriz_A(self):

        # Matriz Jacobiana do modelo SEIR avaliada no ponto de equilíbrio
        A = np.array([
            [-self.mu - self.alpha*self.I_eq, 0.0, -self.alpha*self.S_eq, 0.0],
            [self.alpha*self.I_eq, -self.mu - self.epsilon, self.alpha*self.S_eq, 0.0],
            [0.0, self.epsilon, -self.delta - self.sigma - self.mu, 0.0],
            [0.0, 0.0, self.delta, -self.mu]
        ])

        return A

    def simular(self):

        # Vetor de tempo da simulação
        t = np.arange(0, self.tempo_total + self.h, self.h)

        # Vetor de perturbações em relação ao ponto de equilíbrio
        z = np.zeros((len(t), 4))

        # Estado de equilíbrio e condição inicial do sistema
        x_eq = np.array([self.S_eq, self.E_eq, self.I_eq, self.R_eq])
        x0 = np.array([self.S0, self.E0, self.I0, self.R0])

        # Perturbação inicial
        z[0] = x0 - x_eq

        # Matriz do sistema linearizado discreto pelo método de Euler
        A = self.calcular_matriz_A()
        F = np.eye(4) + self.h*A

        # Propagação temporal do modelo linearizado
        for i in range(len(t) - 1):
            z[i + 1] = F @ z[i]

        # Reconstrução das variáveis originais a partir das perturbações
        S = x_eq[0] + z[:, 0]
        E = x_eq[1] + z[:, 1]
        I = x_eq[2] + z[:, 2]
        R = x_eq[3] + z[:, 3]

        return t, S, E, I, R