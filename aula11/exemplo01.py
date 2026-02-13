import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt 

REGIAO = 'Interior'
try:
    print('Obtendos dados...')

    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    #encondingo= 'utf-8', 'iso-8859-1', 'latin1', 'cp1252'
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')

    df_ocorrencias = df_ocorrencias[
       (df_ocorrencias['ano'] >= 2023) & (df_ocorrencias['ano'] <= 2025)
    ]

    # Ajustando o teto "Grande Niterói"
    df_ocorrencias.loc[df_ocorrencias['regiao'].str.contains('Grande Niter', na=False), 'regiao'] = 'Grande NIterói'
    print(df_ocorrencias['regiao'].unique())

    # Analisando por Região
    df_ocorrencias = df_ocorrencias[df_ocorrencias['regiao'] == REGIAO ]
    print(df_ocorrencias[['regiao','munic', 'roubo_veiculo']])
    # Delimitando as variáveis
    df_roubo_veiculos = df_ocorrencias[['munic', 'roubo_veiculo']]
    
    # Agrupando e quantificando por municipios
    df_roubo_veiculos = df_roubo_veiculos.groupby('munic', as_index=False)['roubo_veiculo'].sum() # Nova formulação após Pandas 3.0.0
    print(df_roubo_veiculos.head())
    

except Exception as e:
    print(f'Erro ao obter dados {e}')


# Obter informações de padrão de roubo de veículos
try:
    print(35 * '--')
    print('\nObtendo informações do padrão de roubos de veículos:')
    array_roubo_veiculos = np.array(df_roubo_veiculos['roubo_veiculo'])

    # Medidas de tendência central
    media = np.mean(array_roubo_veiculos)
    mediana = np.median(array_roubo_veiculos)
    distancia_media_mediana = (media - mediana) / mediana

    print('\nMedidas de tendência central:')
    print(f'Média: {media:.2f}')
    print(f'Mediana: {mediana:.2f}')
    print(f'Distância Média Mediana: {distancia_media_mediana:.2f}')


except Exception as e:
    print(f'Erro ao obter informações... {e}')


# Obtendo medidas estatísticas
try:
    print('\nMedidas de Posição:')
    q1 = np.quantile(array_roubo_veiculos, .25)
    q2 = np.quantile(array_roubo_veiculos, .50)
    q3 = np.quantile(array_roubo_veiculos, .75)
    print(f'q1: {q1}')
    print(f'q2: {q2}')
    print(f'q3: {q3}')

    # Menores
    df_roubo_veiculos_menores = df_roubo_veiculos[df_roubo_veiculos['roubo_veiculo'] < q1]

    # Maiores
    df_roubo_veiculos_maiores = df_roubo_veiculos[df_roubo_veiculos['roubo_veiculo'] > q3]

    print(35 * '--')
    print(f'\nMunicipios de menores ocorrências de roubos de veículos:')
    print(df_roubo_veiculos_menores.sort_values(by='roubo_veiculo', ascending=False))
    print(35 * '--')
    print(f'\nMunicipios de maiores ocorrências de roubos de veículos:')
    print(df_roubo_veiculos_maiores.sort_values(by='roubo_veiculo', ascending=False))
    
    # Medidas de dispersão
    maximo = np.max(array_roubo_veiculos)
    minimo = np.min(array_roubo_veiculos)
    amplitude_total = maximo - minimo

    print(35 * '--')
    print('\nMedidas de Dispersão: ')
    print(f'Máximo: {maximo}')
    print(f'Mínimo: {minimo}')
    print(f'Amplitude Total: {amplitude_total}')

    # Intervalo Interquartil
    iqr = q3 - q1
    
    # Limite Inferior
    limite_inferior = q1 - (1.5 * iqr)

    # Limite Superior
    limite_superior = q3 + (1.5 * iqr)

    # Zona de Corte
    print(35 * '--')
    print(f'Intervalo Interquartil: {iqr}')
    print(f'Limite Inferior: {limite_inferior}')
    print(f'Limite Superior: {limite_superior}')

    # Outliers Inferiores:
    df_roubo_veiculos_outliers_inferiores = df_roubo_veiculos[df_roubo_veiculos['roubo_veiculo'] < limite_inferior]

    # Outliers Superiores:
    df_roubo_veiculos_outliers_superiores = df_roubo_veiculos[df_roubo_veiculos['roubo_veiculo'] > limite_superior]

    print(35 * '--')
    print('Outliers Inferiores: ')
    if len(df_roubo_veiculos_outliers_inferiores) == 0:
        print('Não há outliers inferiores!')
    else:
        print(df_roubo_veiculos_outliers_inferiores)

    print('\nOutliers Superiores: ')
    if len(df_roubo_veiculos_outliers_superiores) == 0:
        print('Não há outliers superiores!')
    else:
        print(df_roubo_veiculos_outliers_superiores.sort_values(by='roubo_veiculo', ascending=False))


except Exception as e:
    print(f'Erro ao obter medidas estatísticas... {e}')


# Medidas de dispersão
try:
    print('\nObtendo medidas de dispersão...')
    
    # Variância: Observar a dispersão de dados
    # Observa-se em relação a média
    # É a média dos quadrados das diferenças entre cada valor e a média
    # O resultado da variância está elevado ao quadrado
    variancia = np.var(array_roubo_veiculos)

    # Distância entre a variância e a média
    distancia_variancia_media = variancia / (media ** 2) * 100


    # Desvio Padrão
    # Observa-se também em relação a média
    # O desvio padrão é a raiz quadrada da variância
    # Apresenta os dados, o quanto cada valor esta se afastando da média,
    # tanto para mais ou para menos
    desvio_padrao = np.std(array_roubo_veiculos)


    # Coeficiente de Variação
    # É a magnitude do Desvio Padrão em relação a média
    coef_variacao = desvio_padrao / media * 100

    print(f'Variância: {variancia}')
    print(f'Distância Variância e Média: {distancia_variancia_media}')
    print(f'Desvio Padrão: {desvio_padrao}')
    print(f'Coeficiente de variação: {coef_variacao}')


except Exception as e:
    print(f'Erro ao calcular medidas de dispersão {e}')


# Medidas de Distribuição
try:
    print('\nCalculando medidas de distribuição...')
    # Assimetria
    # Descreve se a distribuição é simétrica ou assimétrica
    # Indica como os dados estão distribuidos em torno do centro.
    # Concentração em qual lado?

    # Pontos de Observação:
    # -0.5 a 0.5 => Mais Simétrica
    # Entre 0.5 e 1 => Assimetria Moderada
    # Acima de 1 => Assimetria Alta
    assimetria = df_roubo_veiculos['roubo_veiculo'].skew()
    print(f'Assimetria: {assimetria}')


    # Curtose
    curtose = df_roubo_veiculos['roubo_veiculo'].kurtosis()
    print(f'Curtose: {curtose}')
    

except Exception as e:
    print(f'Erro ao obter medidas de distribuição {e}')


# Visualizando os dados
try:
    print('\nVisualizando os dados')

    plt.subplots(2, 2, figsize=(16, 7))

    # Posição 1
    # Com outliers
    plt.subplot(2, 2, 1)
    plt.boxplot(array_roubo_veiculos, vert=False, showmeans=True)


    # Posição 2
    plt.subplot(2, 2, 2)
    plt.hist(array_roubo_veiculos, bins=198, edgecolor='black')
    plt.title('Frequência dos roubos')

    contagem, limites = np.histogram(array_roubo_veiculos, bins=198)

    # print(f'Contagem: \n{contagem} \nLimites: \n{limites}')
    
    print('\nFaixas do Histograma')
    print(30*'--')
    for i in range(len(contagem)):
        if contagem[i] > 0:
            print(
            f'Faixa {i+1}: '
            f'{limites[i]:.0f} até {limites[i+1]:.0f} roubos'
            f' => {contagem[i]} municipios'
         )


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


    # Posição 4
    # Gráfico de Barras
    plt.subplot(2, 2, 4)
    # Ordenando
    # df_roubo_veiculos_outliers_superiores_ordenados = df_roubo_veiculos_outliers_superiores.sort_values(by='roubo_veiculo', ascending=True)
    df_roubo_veiculos_outliers_superiores_ordenados = (
        df_roubo_veiculos_outliers_superiores
            .sort_values(by='roubo_veiculo', ascending=False)
            .head(10)
            .sort_values(by='roubo_veiculo', ascending=True)
    )

    plt.barh(df_roubo_veiculos_outliers_superiores_ordenados['munic'], df_roubo_veiculos_outliers_superiores_ordenados['roubo_veiculo'])

    plt.title('Ranking dos municipios com outliers superiores')


    plt.show()

except Exception as e:
    print(f"Erro ao plotar grafico {e}")

# DIO