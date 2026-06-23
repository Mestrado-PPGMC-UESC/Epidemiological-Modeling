import numpy as np

from ModeloSEIR import ModeloSEIR


class ModeloSEIRNaoLinear(ModeloSEIR):

    def f_s(self, S, E, I, R):

        # Equação diferencial da população suscetível
        return self.gamma*self.N - self.mu*S - self.alpha*S*I

    def f_e(self, S, E, I):

        # Equação diferencial da população exposta
        return self.alpha*S*I - self.mu*E - self.epsilon*E

    def f_i(self, E, I):

        # Equação diferencial da população infectada
        return self.epsilon*E - self.delta*I - self.sigma*I - self.mu*I

    def f_r(self, I, R):

        # Equação diferencial da população recuperada
        return self.delta*I - self.mu*R

    def derivadas(self, S, E, I, R):

        # Calcula as derivadas do sistema SEIR não linear
        dS = self.f_s(S, E, I, R)
        dE = self.f_e(S, E, I)
        dI = self.f_i(E, I)
        dR = self.f_r(I, R)

        return dS, dE, dI, dR

    def simular(self):

        # Vetor de tempo da simulação
        t = np.arange(0, self.tempo_total + self.h, self.h)

        # Vetores das populações suscetível, exposta, infectada e recuperada
        S = np.zeros(len(t))
        E = np.zeros(len(t))
        I = np.zeros(len(t))
        R = np.zeros(len(t))

        # Condições iniciais
        S[0] = self.S0
        E[0] = self.E0
        I[0] = self.I0
        R[0] = self.R0

        # Integração numérica pelo método de Euler explícito
        for i in range(len(t) - 1):
            dS, dE, dI, dR = self.derivadas(S[i], E[i], I[i], R[i])

            S[i + 1] = S[i] + self.h*dS
            E[i + 1] = E[i] + self.h*dE
            I[i + 1] = I[i] + self.h*dI
            R[i + 1] = R[i] + self.h*dR

        return t, S, E, I, R