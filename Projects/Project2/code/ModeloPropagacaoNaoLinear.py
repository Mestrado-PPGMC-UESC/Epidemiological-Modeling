import numpy as np

from ModeloPropagacao import ModeloPropagacao


class ModeloPropagacaoNaoLinear(ModeloPropagacao):

    def f_i(self, I, S):
        return -self.beta * self.k * S * I

    def f_s(self, I, S, R):
        return self.beta * self.k * S * I - self.alpha * S * (S + R)

    def f_r(self, S, R):
        return self.alpha * S * (S + R)

    def simular(self):

        t = np.arange(0, self.tempo_total + self.h, self.h)

        I = np.zeros(len(t))
        S = np.zeros(len(t))
        R = np.zeros(len(t))

        I[0] = self.I0
        S[0] = self.S0
        R[0] = self.R0

        for i in range(len(t) - 1):

            I[i + 1] = I[i] + self.h * self.f_i(I[i], S[i])
            S[i + 1] = S[i] + self.h * self.f_s(I[i], S[i], R[i])
            R[i + 1] = R[i] + self.h * self.f_r(S[i], R[i])

        return t, I, S, R

    def derivadas(self, I, S, R):

        dI = self.f_i(I, S)
        dS = self.f_s(I, S, R)
        dR = self.f_r(S, R)

        return dI, dS, dR