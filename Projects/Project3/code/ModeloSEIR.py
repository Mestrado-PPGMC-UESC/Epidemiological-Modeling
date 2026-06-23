class ModeloSEIR:

    def __init__(self, gamma, mu, alpha, epsilon, delta, sigma, N, S0, E0, I0, R0, passo_tempo, tempo_total):

        # Parâmetros do modelo SEIR
        self.gamma = gamma        # Taxa de natalidade
        self.mu = mu              # Taxa de mortalidade natural
        self.alpha = alpha        # Taxa de transmissão
        self.epsilon = epsilon    # Taxa de passagem de exposto para infectado
        self.delta = delta        # Taxa de recuperação
        self.sigma = sigma        # Taxa de mortalidade por infecção
        self.N = N                # População total inicial

        # Condições iniciais
        self.S0 = S0
        self.E0 = E0
        self.I0 = I0
        self.R0 = R0

        # Configurações da simulação
        self.h = passo_tempo
        self.tempo_total = tempo_total

    def simular(self):

        # Método abstrato a ser implementado pelas subclasses
        raise NotImplementedError("Subclasse deve implementar simular()")