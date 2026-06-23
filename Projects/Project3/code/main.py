import numpy as np

from ModeloSEIRNaoLinear import ModeloSEIRNaoLinear
from simulacao import avaliar_caso, plotar_resultados_2x2


def calcular_R0_basico(gamma, mu, alpha, epsilon, delta, sigma, N):

    # Número básico de reprodução do modelo SEIR da aula
    R0_basico = epsilon*alpha*gamma*N / (mu*(mu + epsilon)*(mu + delta + sigma))

    return R0_basico


def calcular_ponto_livre_infeccao(gamma, mu, N):

    # Ponto P1: livre de infecção
    S_eq = gamma*N/mu
    E_eq = 0.0
    I_eq = 0.0
    R_eq = 0.0

    return S_eq, E_eq, I_eq, R_eq


def calcular_ponto_endemico(gamma, mu, alpha, epsilon, delta, sigma, N):

    # Ponto P2: equilíbrio endêmico
    R0_basico = calcular_R0_basico(gamma, mu, alpha, epsilon, delta, sigma, N)

    if R0_basico <= 1:
        return None

    S_eq = (mu + epsilon)*(mu + delta + sigma)/(alpha*epsilon)
    I_eq = (mu/alpha)*(R0_basico - 1)
    E_eq = ((mu + delta + sigma)/epsilon)*I_eq
    R_eq = (delta/mu)*I_eq

    return S_eq, E_eq, I_eq, R_eq


def imprimir_ponto(nome, ponto):

    # Imprime o ponto de equilíbrio
    S_eq, E_eq, I_eq, R_eq = ponto

    print(f"\n{nome}")
    print("-" * len(nome))
    print(f"S*: {S_eq:.6f}")
    print(f"E*: {E_eq:.6f}")
    print(f"I*: {I_eq:.6f}")
    print(f"R*: {R_eq:.6f}")


def main():

    # Parâmetros do modelo SEIR
    gamma = 0.01
    mu = 0.01
    alpha = 0.9
    epsilon = 0.2
    delta = 0.1
    sigma = 0.0
    N = 1.0

    # Condições iniciais
    S0 = 0.9
    E0 = 0.0
    I0 = 0.1
    R0 = 0.0

    # Configurações da simulação
    h = 0.01
    T = 200

    # Calcula o número básico de reprodução
    R0_basico = calcular_R0_basico(gamma, mu, alpha, epsilon, delta, sigma, N)

    print("\nParâmetros da simulação")
    print("-----------------------")
    print(f"gamma: {gamma}")
    print(f"mu: {mu}")
    print(f"alpha: {alpha}")
    print(f"epsilon: {epsilon}")
    print(f"delta: {delta}")
    print(f"sigma: {sigma}")
    print(f"N: {N}")
    print(f"R0 básico: {R0_basico:.6f}")

    # Simula o modelo SEIR não linear original
    modelo_nl = ModeloSEIRNaoLinear(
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
        passo_tempo=h,
        tempo_total=T
    )

    t_nl, S_nl, E_nl, I_nl, R_nl = modelo_nl.simular()

    # Calcula os pontos de equilíbrio
    P1 = calcular_ponto_livre_infeccao(gamma, mu, N)
    P2 = calcular_ponto_endemico(gamma, mu, alpha, epsilon, delta, sigma, N)

    imprimir_ponto("P1 - Ponto livre de infecção", P1)

    if P2 is not None:
        imprimir_ponto("P2 - Ponto endêmico", P2)
    else:
        print("\nP2 - Ponto endêmico")
        print("-------------------")
        print("Não existe ponto endêmico positivo, pois R0 básico <= 1.")

    # Avalia o modelo linearizado em P1
    resultado_P1 = avaliar_caso(
        nome="Linearizado em P1",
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
        h=h,
        T=T,
        S_nl=S_nl,
        E_nl=E_nl,
        I_nl=I_nl,
        R_nl=R_nl,
        S_eq=P1[0],
        E_eq=P1[1],
        I_eq=P1[2],
        R_eq=P1[3]
    )

    resultados_casos = [resultado_P1]

    # Avalia o modelo linearizado em P2, caso ele exista
    if P2 is not None:

        resultado_P2 = avaliar_caso(
            nome="Linearizado em P2",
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
            h=h,
            T=T,
            S_nl=S_nl,
            E_nl=E_nl,
            I_nl=I_nl,
            R_nl=R_nl,
            S_eq=P2[0],
            E_eq=P2[1],
            I_eq=P2[2],
            R_eq=P2[3]
        )

        resultados_casos.append(resultado_P2)

    # Plota o modelo não linear e os modelos linearizados
    plotar_resultados_2x2(t_nl, S_nl, E_nl, I_nl, R_nl, resultados_casos)


if __name__ == "__main__":
    main()