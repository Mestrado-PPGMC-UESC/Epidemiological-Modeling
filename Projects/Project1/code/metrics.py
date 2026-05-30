import numpy as np
import matplotlib.pyplot as plt


def calcular_nrmse(referencia, aproximacao):

    # Calcula o erro quadrático médio normalizado pela raiz
    rmse = np.sqrt(np.mean((referencia - aproximacao)**2))

    # Calcula a média absoluta da referência usada na normalização
    media = np.mean(np.abs(referencia))

    # Retorna o erro normalizado
    return rmse / media