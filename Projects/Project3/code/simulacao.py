import matplotlib.pyplot as plt
import numpy as np

from metrics import calcular_nrmse
from ModeloSEIRLinearizado import ModeloSEIRLinearizado


def plotar_populacoes(resultados):

    # Plota as populações S, E, I e R para cada modelo simulado
    for nome, resultado in resultados.items():

        t, S, E, I, R = resultado

        plt.figure(figsize=(10, 5))

        plt.plot(t, S, linewidth=2, linestyle="-", label="Suscetíveis")
        plt.plot(t, E, linewidth=2, linestyle="--", label="Expostos")
        plt.plot(t, I, linewidth=2, linestyle=":", label="Infectados")
        plt.plot(t, R, linewidth=2, linestyle="-.", label="Recuperados")

        plt.title(nome)
        plt.xlabel("Tempo")
        plt.ylabel("População")

        plt.legend()
        plt.grid(True)

        plt.tight_layout()
        plt.show()


def calcular_erros(S_nl, E_nl, I_nl, R_nl, S_lin, E_lin, I_lin, R_lin):

    # Calcula o NRMSE de cada população em relação ao modelo não linear
    nrmse_S = calcular_nrmse(S_nl, S_lin)
    nrmse_E = calcular_nrmse(E_nl, E_lin)
    nrmse_I = calcular_nrmse(I_nl, I_lin)
    nrmse_R = calcular_nrmse(R_nl, R_lin)

    # Calcula o erro médio entre as quatro populações
    erro_medio = (nrmse_S + nrmse_E + nrmse_I + nrmse_R) / 4

    return nrmse_S, nrmse_E, nrmse_I, nrmse_R, erro_medio


def simular_linearizado(gamma, mu, alpha, epsilon, delta, sigma, N, S0, E0, I0, R0, h, T,
                        S_eq, E_eq, I_eq, R_eq):

    # Cria o modelo linearizado em torno do ponto de equilíbrio escolhido
    modelo_lin = ModeloSEIRLinearizado(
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
        tempo_total=T,
        S_eq=S_eq,
        E_eq=E_eq,
        I_eq=I_eq,
        R_eq=R_eq
    )

    # Executa a simulação do modelo linearizado
    t_lin, S_lin, E_lin, I_lin, R_lin = modelo_lin.simular()

    return t_lin, S_lin, E_lin, I_lin, R_lin, modelo_lin


def imprimir_resultado(nome, S_eq, E_eq, I_eq, R_eq, autovalores, nrmse_S, nrmse_E, nrmse_I, nrmse_R, erro_medio):

    # Imprime os resultados associados ao ponto de equilíbrio analisado
    print(f"\n{nome}")
    print("-" * len(nome))
    print(f"S*: {S_eq:.6f}")
    print(f"E*: {E_eq:.6f}")
    print(f"I*: {I_eq:.6f}")
    print(f"R*: {R_eq:.6f}")

    print("\nAutovalores:")
    for i, lamb in enumerate(autovalores, start=1):
        print(f"lambda_{i}: {lamb:.6f}")

    print(f"\nNRMSE S: {100*nrmse_S:.2f} %")
    print(f"NRMSE E: {100*nrmse_E:.2f} %")
    print(f"NRMSE I: {100*nrmse_I:.2f} %")
    print(f"NRMSE R: {100*nrmse_R:.2f} %")
    print(f"NRMSE médio: {100*erro_medio:.2f} %")


def avaliar_caso(nome, gamma, mu, alpha, epsilon, delta, sigma, N, S0, E0, I0, R0, h, T,
                 S_nl, E_nl, I_nl, R_nl, S_eq, E_eq, I_eq, R_eq):

    # Simula o modelo linearizado para o ponto de equilíbrio escolhido
    t_lin, S_lin, E_lin, I_lin, R_lin, modelo_lin = simular_linearizado(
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
        S_eq=S_eq,
        E_eq=E_eq,
        I_eq=I_eq,
        R_eq=R_eq
    )

    # Calcula os erros entre o modelo não linear e o modelo linearizado
    nrmse_S, nrmse_E, nrmse_I, nrmse_R, erro_medio = calcular_erros(
        S_nl,
        E_nl,
        I_nl,
        R_nl,
        S_lin,
        E_lin,
        I_lin,
        R_lin
    )

    # Calcula os autovalores da matriz Jacobiana
    A = modelo_lin.calcular_matriz_A()
    autovalores = np.linalg.eigvals(A)

    # Imprime os resultados do caso analisado
    imprimir_resultado(
        nome,
        S_eq,
        E_eq,
        I_eq,
        R_eq,
        autovalores,
        nrmse_S,
        nrmse_E,
        nrmse_I,
        nrmse_R,
        erro_medio
    )

    # Organiza os resultados em um dicionário para uso posterior nos gráficos
    resultado = {
        "nome": nome,
        "S_eq": S_eq,
        "E_eq": E_eq,
        "I_eq": I_eq,
        "R_eq": R_eq,
        "autovalores": autovalores,
        "erro_medio": erro_medio,
        "t_lin": t_lin,
        "S_lin": S_lin,
        "E_lin": E_lin,
        "I_lin": I_lin,
        "R_lin": R_lin
    }

    return resultado


def plotar_resultados_2x2(t_nl, S_nl, E_nl, I_nl, R_nl, resultados_casos):

    # Cria uma figura com quatro gráficos: um não linear e até três linearizados
    fig, axs = plt.subplots(2, 2, figsize=(16, 9), constrained_layout=True)

    # Transforma a matriz de eixos em vetor para facilitar o acesso
    axs = axs.flatten()

    # Plota o modelo não linear no primeiro gráfico
    linha_S, = axs[0].plot(t_nl, S_nl, label="S")
    linha_E, = axs[0].plot(t_nl, E_nl, label="E")
    linha_I, = axs[0].plot(t_nl, I_nl, label="I")
    linha_R, = axs[0].plot(t_nl, R_nl, label="R")

    axs[0].set_title("Modelo não linear", fontsize=12, pad=12)
    axs[0].set_xlabel("Tempo")
    axs[0].set_ylabel("População")
    axs[0].grid(True)

    # Plota os modelos linearizados nos gráficos restantes
    for i, resultado in enumerate(resultados_casos[:3], start=1):

        ax = axs[i]

        nome = resultado["nome"]

        t_lin = resultado["t_lin"]
        S_lin = resultado["S_lin"]
        E_lin = resultado["E_lin"]
        I_lin = resultado["I_lin"]
        R_lin = resultado["R_lin"]

        ax.plot(t_lin, S_lin)
        ax.plot(t_lin, E_lin)
        ax.plot(t_lin, I_lin)
        ax.plot(t_lin, R_lin)

        ax.set_title(nome, fontsize=12, pad=12)
        ax.set_xlabel("Tempo")
        ax.set_ylabel("População")
        ax.grid(True)

    # Remove gráficos vazios, caso tenha menos de três casos linearizados
    for j in range(len(resultados_casos) + 1, 4):
        axs[j].axis("off")

    # Cria uma legenda única para todos os gráficos
    fig.legend(
        handles=[linha_S, linha_E, linha_I, linha_R],
        labels=["S", "E", "I", "R"],
        loc="upper center",
        ncol=4,
        fontsize=11
    )

    plt.show()