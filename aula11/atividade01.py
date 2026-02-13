import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt

# Obtendo Dados
try:
    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')

    df_estelionato = df_ocorrencias[['mes_ano', 'estelionato']]

    df_ordenados = df_estelionato.groupby('mes_ano', as_index=False)['estelionato'].sum()

    print('Lista mês/ano de Registros de Estelionatos:')
    print(df_ordenados)

except Exception as e:
    print(f'Erro ao obter dados {e}')

# Obtendo Informações
try:
    array_estelionato = np.array(df_ordenados['estelionato'])

    # Obtendo medidas de tendência central
    media = np.mean(array_estelionato)
    mediana = np.median(array_estelionato)
    distancia_media_mediana = (media - mediana) / mediana

    print('\nMedidas de Tendência Central:')
    print(f'Média: {media:.3f}')
    print(f'Mediana: {mediana:.3f}')
    print(f'Distância Média Mediana: {distancia_media_mediana:.3f}')

except Exception as e:
    print(f'Erro ao obter informações {e}')


# Obtendo medidas estatísticas
try:
    q1 = np.quantile(array_estelionato, .25)
    q2 = np.quantile(array_estelionato, .50)
    q3 = np.quantile(array_estelionato, .75)

    df_estelionato_menores = df_ordenados[df_ordenados['estelionato'] < q1]

    df_estelionato_maiores = df_ordenados[df_ordenados['estelionato'] > q3]

    print('\nMês/Ano de menores concentração de registros de estelionatos:')
    print(df_estelionato_menores.sort_values(by='estelionato').head(10))

    print('\nMês/Ano de maiores concentração de registros de estelionatos:')
    print(df_estelionato_maiores.sort_values(by='estelionato', ascending=False).head(10))

    maximo = np.max(array_estelionato)
    minimo = np.min(array_estelionato)
    amplitude_total = maximo - minimo

    print(35 * '--')
    print('\nMedidas de Dispersão: ')
    print(f'Máximo: {maximo}')
    print(f'Mínimo: {minimo}')
    print(f'Amplitude Total: {amplitude_total}')

    iqr = q3 - q1
    
    limite_inferior = q1 - (1.5 * iqr)

    limite_superior = q3 + (1.5 * iqr)

    print(35 * '--')
    print(f'Intervalor Interquartil: {iqr}')
    print(f'Limite Inferior: {limite_inferior}')
    print(f'Limite Superior: {limite_superior}')

    df_estelionato_outliers_inferiores = df_ordenados[df_ordenados['estelionato'] < limite_inferior]

    df_estelionato_outliers_superiores = df_ordenados[df_ordenados['estelionato'] > limite_superior]

    if len(df_estelionato_outliers_inferiores) == 0:
        print('Não há outliers inferiores!')
    else:
        print(df_estelionato_outliers_inferiores)

    if len(df_estelionato_outliers_superiores) == 0:
        print('Não há outliers superiores!')
    else:
        print(df_estelionato_outliers_superiores.sort_values(by='estelionato', ascending=False).head(10))

except Exception as e:
    print(f'Erro ao obter medidas estatisticas {e}')


try:
    print('\nObtendo medidas de dispersão...')
    variancia = np.var(array_estelionato)

    distancia_variancia_media = variancia / (media ** 2) * 100

    desvio_padrao = np.std(array_estelionato)

    coef_variacao = desvio_padrao / media * 100

    print(f'Variância: {variancia}')
    print(f'Distância Variância e Média: {distancia_variancia_media}')
    print(f'Desvio Padrão: {desvio_padrao}')
    print(f'Coeficiente de variação: {coef_variacao}')

except Exception as e:
    print(f'Erro ao obter medidas de dispersão {e}')

try:
    print('\nCalculando medidas de distribuição...')
    assimetria = df_ordenados['estelionato'].skew()
    print(f'Assimetria: {assimetria}')


    curtose = df_ordenados['estelionato'].kurtosis()
    print(f'Curtose: {curtose}')
    

except Exception as e:
    print(f'Erro ao obter medidas de distribuição {e}')

try:
    print('\nVisualizando os dados')

    plt.subplots(2, 2, figsize=(16, 7))

    # Posição 1
    # Com outliers
    plt.subplot(2, 2, 1)
    plt.boxplot(array_estelionato, vert=False, showmeans=True)


    # Posição 2
    plt.subplot(2, 2, 2)
    plt.hist(array_estelionato, bins=100, edgecolor='black')
    plt.title('Frequência dos Estelionatos')
    

    # Posição 3
    plt.subplot(2, 2, 3)
    plt.text(0.1, 0.9, f'Média: {media:.2f}', fontsize=12)
    plt.text(0.1, 0.8, f'Mediana: {mediana:.2f}', fontsize=12)
    plt.text(0.1, 0.7, f'Distância: {distancia_media_mediana:.2f}', fontsize=12)
    plt.text(0.1, 0.6, f'Limite Inferior: {limite_inferior}', fontsize=12)
    plt.text(0.1, 0.5, f'Menor Valor: {minimo:.2f}', fontsize=12)
    plt.text(0.1, 0.4, f'Q1: {q1}', fontsize=12)
    plt.text(0.1, 0.3, f'Q3: {q3}', fontsize=12)
    plt.text(0.1, 0.2, f'Limite Superior: {limite_superior}', fontsize=12)
    plt.text(0.1, 0.1, f'Maior Valor: {maximo}', fontsize=12)

    
    plt.text(0.6, 0.9, f'Amplitude: {amplitude_total}', fontsize=12)
    plt.text(0.6, 0.8, f'IQR: {iqr}', fontsize=12)
    plt.text(0.6, 0.7, f'Variância: {variancia:.2f}', fontsize=12)
    plt.text(0.6, 0.6, f'Dist. Var. e Media: {distancia_variancia_media:.2f}', fontsize=12)
    plt.text(0.6, 0.5, f'Desvio Padrão: {desvio_padrao:.2f}', fontsize=12)
    plt.text(0.6, 0.4, f'Coef. Variação: {coef_variacao:.2f}', fontsize=12)
    plt.text(0.6, 0.3, f'Assimetria : {assimetria:.2f}', fontsize=12 )
    plt.text(0.6, 0.2, f'Curtose : {curtose:.2f}', fontsize=12 )


    # Posição 4
    # Gráfico de Barras
    plt.subplot(2, 2, 4)
    # Ordenando
    # df_roubo_veiculos_outliers_superiores_ordenados = df_roubo_veiculos_outliers_superiores.sort_values(by='roubo_veiculo', ascending=True)
    df_estelionato_outliers_superiores_ordenados = (
        df_estelionato_outliers_superiores
            .sort_values(by='estelionato', ascending=False)
            .head(10)
            .sort_values(by='estelionato', ascending=True)
    )

    plt.barh(df_estelionato_outliers_superiores_ordenados['mes_ano'], df_estelionato_outliers_superiores_ordenados['estelionato'])

    plt.title('Ranking dos anos e meses com outliers superiores')


    plt.show()

except Exception as e:
    print(f"Erro ao plotar grafico {e}")

# DIO

