import numpy as np

from ModeloSIS import ModeloSIS


class ModeloSISNaoLinear(ModeloSIS):

    def f_s(self, S, I):

        # Equação diferencial da população suscetível
        return -self.alpha*S*I + self.beta*I + self.gamma*self.N - self.gamma*S

    def f_i(self, S, I):

        # Equação diferencial da população infectada
        return self.alpha*S*I - self.beta*I - self.gamma*I

    def derivadas(self, S, I):

        # Calcula as derivadas do sistema não linear
        dS = self.f_s(S, I)
        dI = self.f_i(S, I)

        return dS, dI

    def simular(self):

        # Vetor de tempo da simulação
        t = np.arange(0, self.tempo_total + self.h, self.h)

        # Vetores das populações suscetível e infectada
        S = np.zeros(len(t))
        I = np.zeros(len(t))

        # Condições iniciais
        S[0] = self.S0
        I[0] = self.I0

        # Integração numérica pelo método de Euler explícito
        for k in range(len(t) - 1):
            dS, dI = self.derivadas(S[k], I[k])

            S[k + 1] = S[k] + self.h*dS
            I[k + 1] = I[k] + self.h*dI

        return t, S, I