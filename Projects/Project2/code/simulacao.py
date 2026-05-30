import matplotlib.pyplot as plt
import numpy as np

from metrics import calcular_nrmse
from ModeloLinearizado import ModeloPropagacaoLinearizado

def plotar_populacoes(resultados):

    for nome, resultado in resultados.items():

        t, I, S, R = resultado

        plt.figure(figsize=(10, 5))

        plt.plot(t, I, linewidth=2, linestyle="-", label="Ignorantes")
        plt.plot(t, S, linewidth=2, linestyle="--", label="Espalhadores")
        plt.plot(t, R, linewidth=2, linestyle=":", label="Sufocadores")

        plt.title(nome)
        plt.xlabel("Tempo")
        plt.ylabel("População")

        plt.legend()
        plt.grid(True)

        plt.tight_layout()
        plt.show()


def calcular_erros(I_nl, S_nl, R_nl, I_lin, S_lin, R_lin):

    nrmse_I = calcular_nrmse(I_nl, I_lin)
    nrmse_S = calcular_nrmse(S_nl, S_lin)
    nrmse_R = calcular_nrmse(R_nl, R_lin)

    erro_medio = (nrmse_I + nrmse_S + nrmse_R) / 3

    return nrmse_I, nrmse_S, nrmse_R, erro_medio


def simular_linearizado(beta, alpha, k, N, I0, S0, R0, h, T, I_eq):

    R_eq = N - I_eq

    modelo_lin = ModeloPropagacaoLinearizado(
        beta=beta,
        alpha=alpha,
        k=k,
        N=N,
        I0=I0,
        S0=S0,
        R0=R0,
        passo_tempo=h,
        tempo_total=T,
        I_eq=I_eq,
        R_eq=R_eq
    )

    t_lin, I_lin, S_lin, R_lin = modelo_lin.simular()

    return t_lin, I_lin, S_lin, R_lin, R_eq


def imprimir_resultado(nome, I_eq, R_eq, lambda_2, nrmse_I, nrmse_S, nrmse_R, erro_medio):

    print(f"\n{nome}")
    print("-" * len(nome))
    print(f"I*: {I_eq:.4f}")
    print(f"S*: {0.0:.4f}")
    print(f"R*: {R_eq:.4f}")
    print(f"lambda_2: {lambda_2:.6f}")
    print(f"NRMSE I: {100 * nrmse_I:.2f} %")
    print(f"NRMSE S: {100 * nrmse_S:.2f} %")
    print(f"NRMSE R: {100 * nrmse_R:.2f} %")
    print(f"NRMSE médio: {100 * erro_medio:.2f} %")
    
def avaliar_caso(nome, beta, alpha, k, N, I0, S0, R0, h, T, I_nl, S_nl, R_nl, I_eq):

    t_lin, I_lin, S_lin, R_lin, R_eq = simular_linearizado(
        beta=beta,
        alpha=alpha,
        k=k,
        N=N,
        I0=I0,
        S0=S0,
        R0=R0,
        h=h,
        T=T,
        I_eq=I_eq
    )

    nrmse_I, nrmse_S, nrmse_R, erro_medio = calcular_erros(
        I_nl,
        S_nl,
        R_nl,
        I_lin,
        S_lin,
        R_lin
    )

    lambda_2 = beta * k * I_eq - alpha * R_eq

    imprimir_resultado(
        nome,
        I_eq,
        R_eq,
        lambda_2,
        nrmse_I,
        nrmse_S,
        nrmse_R,
        erro_medio
    )

    resultado = {
        "nome": nome,
        "I_eq": I_eq,
        "R_eq": R_eq,
        "lambda_2": lambda_2,
        "erro_medio": erro_medio,
        "t_lin": t_lin,
        "I_lin": I_lin,
        "S_lin": S_lin,
        "R_lin": R_lin
    }

    return resultado


def buscar_melhor_ponto(beta, alpha, k, N, I0, S0, R0, h, T, I_nl, S_nl, R_nl):

    melhor_I = None
    menor_erro = np.inf

    for I_eq in np.arange(0.01, 1.00, 0.01):

        t_lin, I_lin, S_lin, R_lin, R_eq = simular_linearizado(
            beta=beta,
            alpha=alpha,
            k=k,
            N=N,
            I0=I0,
            S0=S0,
            R0=R0,
            h=h,
            T=T,
            I_eq=I_eq
        )

        nrmse_I, nrmse_S, nrmse_R, erro_medio = calcular_erros(
            I_nl,
            S_nl,
            R_nl,
            I_lin,
            S_lin,
            R_lin
        )

        if erro_medio < menor_erro:
            menor_erro = erro_medio
            melhor_I = I_eq

    return melhor_I

def plotar_resultados_2x2(t_nl, I_nl, S_nl, R_nl, resultados_casos):

    fig, axs = plt.subplots(
        2,
        2,
        figsize=(16, 9),
        constrained_layout=True
    )

    axs = axs.flatten()

    # --------------------------------------------------
    # Gráfico 1: modelo não linear
    # --------------------------------------------------
    linha_I, = axs[0].plot(t_nl, I_nl, label="I")
    linha_S, = axs[0].plot(t_nl, S_nl, label="S")
    linha_R, = axs[0].plot(t_nl, R_nl, label="R")

    axs[0].set_title("Modelo não linear", fontsize=12, pad=12)
    axs[0].set_xlabel("Tempo")
    axs[0].set_ylabel("População")
    axs[0].grid(True)

    # --------------------------------------------------
    # Gráficos 2, 3 e 4: modelos linearizados
    # --------------------------------------------------
    for i, resultado in enumerate(resultados_casos[:3], start=1):

        ax = axs[i]

        nome = resultado["nome"]

        t_lin = resultado["t_lin"]
        I_lin = resultado["I_lin"]
        S_lin = resultado["S_lin"]
        R_lin = resultado["R_lin"]

        ax.plot(t_lin, I_lin)
        ax.plot(t_lin, S_lin)
        ax.plot(t_lin, R_lin)

        ax.set_title(nome, fontsize=12, pad=12)
        ax.set_xlabel("Tempo")
        ax.set_ylabel("População")
        ax.grid(True)

    # --------------------------------------------------
    # Legenda única para a figura inteira
    # --------------------------------------------------
    fig.legend(
        handles=[linha_I, linha_S, linha_R],
        labels=["I", "S", "R"],
        loc="upper center",
        ncol=3,
        fontsize=11
    )

    plt.show()