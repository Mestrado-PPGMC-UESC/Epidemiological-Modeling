import numpy as np


def calcular_nrmse(referencia, aproximacao):

    # Calcula o erro quadrático médio entre a referência e a aproximação
    rmse = np.sqrt(np.mean((referencia - aproximacao)**2))

    # Calcula a média absoluta da referência para normalizar o erro
    media = np.mean(np.abs(referencia))

    # Retorna o erro quadrático médio normalizado
    return rmse / media