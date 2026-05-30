from ModeloSISNaoLinear import ModeloSISNaoLinear
from ModeloSISPontoEstavel import ModeloSISPontoEstavel
from ModeloSISPontoInstavel import ModeloSISPontoInstavel

from simulacao import (
    executar_varios,
    plotar_infectados,
    plotar_suscetiveis,
    plotar_erro
)

from config import (
    ALPHA,
    BETA,
    GAMMA,
    N,
    S0,
    I0,
    PASSO_TEMPO,
    TEMPO_TOTAL
)


def main():

    modelos = {

        "SIS não linear": ModeloSISNaoLinear(
            alpha=ALPHA,
            beta=BETA,
            gamma=GAMMA,
            N=N,
            S0=S0,
            I0=I0,
            passo_tempo=PASSO_TEMPO,
            tempo_total=TEMPO_TOTAL
        ),

        "Linearizado - ponto estável": ModeloSISPontoEstavel(
            alpha=ALPHA,
            beta=BETA,
            gamma=GAMMA,
            N=N,
            S0=S0,
            I0=I0,
            passo_tempo=PASSO_TEMPO,
            tempo_total=TEMPO_TOTAL
        ),

        "Linearizado - ponto instável": ModeloSISPontoInstavel(
            alpha=ALPHA,
            beta=BETA,
            gamma=GAMMA,
            N=N,
            S0=S0,
            I0=I0,
            passo_tempo=PASSO_TEMPO,
            tempo_total=TEMPO_TOTAL
        )
    }

    resultados = executar_varios(modelos)

    plotar_infectados(resultados)
    plotar_suscetiveis(resultados)
    plotar_erro(resultados)


if __name__ == "__main__":
    main()