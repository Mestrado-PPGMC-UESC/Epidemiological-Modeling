import matplotlib.pyplot as plt

from metrics import calcular_nrmse


def executar(modelo):

    # Executa a simulação de um modelo
    return modelo.simular()


def executar_varios(modelos):

    # Dicionário para armazenar os resultados de cada modelo
    resultados = {}

    # Executa cada modelo e armazena o resultado pelo nome
    for nome, modelo in modelos.items():
        resultados[nome] = executar(modelo)

    return resultados


def plotar_infectados(resultados):

    # Cria a figura para comparar a população infectada
    plt.figure(figsize=(10, 5))

    # Plota a curva de infectados para cada modelo
    for nome, resultado in resultados.items():
        t, S, I = resultado
        plt.plot(t, I, linewidth=2, label=nome)

    plt.title("Modelo SIS: não linear vs linearizado")
    plt.xlabel("Tempo")
    plt.ylabel("Infectados")
    plt.legend()
    plt.grid(True)
    plt.show()


def plotar_suscetiveis(resultados):

    # Cria a figura para comparar a população suscetível
    plt.figure(figsize=(10, 5))

    # Plota a curva de suscetíveis para cada modelo
    for nome, resultado in resultados.items():
        t, S, I = resultado
        plt.plot(t, S, linewidth=2, label=nome)

    plt.title("Suscetíveis no modelo SIS")
    plt.xlabel("Tempo")
    plt.ylabel("Suscetíveis")
    plt.legend()
    plt.grid(True)
    plt.show()


def plotar_erro(resultados):

    # Usa o modelo não linear como referência para o cálculo dos erros
    t_ref, S_ref, I_ref = resultados["SIS não linear"]

    # Cria dois gráficos: erro dos infectados e erro dos suscetíveis
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

    # Calcula e plota os erros dos modelos linearizados
    for nome, (t, S, I) in resultados.items():

        if nome == "SIS não linear":
            continue

        erro_S = S_ref - S
        erro_I = I_ref - I

        ax1.plot(t, erro_I, linewidth=2, label=nome)
        ax2.plot(t, erro_S, linewidth=2, label=nome)

        nrmse_I = calcular_nrmse(I_ref, I)
        nrmse_S = calcular_nrmse(S_ref, S)

        print(
            f"\n{nome}\n"
            f"NRMSE Infectados: {nrmse_I:.6f}\n"
            f"NRMSE Suscetíveis: {nrmse_S:.6f}"
        )

    # Configurações do gráfico de erro dos infectados
    ax1.set_title("Erro entre modelos - Infectados")
    ax1.set_ylabel("Erro")
    ax1.grid(True)
    ax1.legend()

    # Configurações do gráfico de erro dos suscetíveis
    ax2.set_title("Erro entre modelos - Suscetíveis")
    ax2.set_xlabel("Tempo")
    ax2.set_ylabel("Erro")
    ax2.grid(True)
    ax2.legend()

    plt.tight_layout()
    plt.show()