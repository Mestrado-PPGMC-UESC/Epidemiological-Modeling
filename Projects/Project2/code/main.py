import numpy as np
import matplotlib.pyplot as plt

from metrics import calcular_nrmse
from ModeloPropagacaoNaoLinear import ModeloPropagacaoNaoLinear
from ModeloLinearizado import ModeloPropagacaoLinearizado
from simulacao import buscar_melhor_ponto,avaliar_caso,imprimir_resultado,simular_linearizado,calcular_erros,plotar_resultados_2x2


def main():

    beta = 0.04
    alpha = 0.03
    k = 0.8
    N = 1.0

    I0 = 0.1
    S0 = 0.9
    R0 = 0.0

    h = 0.01
    T = 1000

    modelo_nl = ModeloPropagacaoNaoLinear(
        beta=beta,
        alpha=alpha,
        k=k,
        N=N,
        I0=I0,
        S0=S0,
        R0=R0,
        passo_tempo=h,
        tempo_total=T
    )

    t_nl, I_nl, S_nl, R_nl = modelo_nl.simular()

    I_critico = alpha * N / (beta * k + alpha)

    melhor_I = buscar_melhor_ponto(
        beta=beta,
        alpha=alpha,
        k=k,
        N=N,
        I0=I0,
        S0=S0,
        R0=R0,
        h=h,
        T=T,
        I_nl=I_nl,
        S_nl=S_nl,
        R_nl=R_nl
    )

    casos = [
        ("Linearizado em P*=(0.2,0,0.8)", 0.2),
        ("Linearizado em P*=(0.8,0,0.2)", 0.8),
        (f"Linearizado no melhor ponto I*={melhor_I:.4f}", melhor_I)
    ]

    resultados_casos = []

    for nome, I_eq in casos:

        resultado = avaliar_caso(
            nome=nome,
            beta=beta,
            alpha=alpha,
            k=k,
            N=N,
            I0=I0,
            S0=S0,
            R0=R0,
            h=h,
            T=T,
            I_nl=I_nl,
            S_nl=S_nl,
            R_nl=R_nl,
            I_eq=I_eq
        )

        resultados_casos.append(resultado)

    plotar_resultados_2x2(
        t_nl=t_nl,
        I_nl=I_nl,
        S_nl=S_nl,
        R_nl=R_nl,
        resultados_casos=resultados_casos
    )


if __name__ == "__main__":
    main()