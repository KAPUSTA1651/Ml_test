import matplotlib.pyplot as plt # Построение простых графиков
import seaborn as sns    # Библиотека построена на базе matplotlib, она построена поверх matplotlib, её используют из-за простых команд и красочных выводов 
import pandas as pd      # Работа с таблицами и бд


df = pd.read_csv('Dataset/Airline_Delay_Cause.csv') # Читаем файл с помощью библиотеки pandas
carrier_ct = df['carrier_ct'] # Запрашиваем столбик по названию

sns.histplot(carrier_ct, kde=True) # Надстравиваем красивый график спомощью seaborn
plt.title("Распределение задержек по вине авиакомпании") # Название графика
plt.show() # Запускаем показ графика

