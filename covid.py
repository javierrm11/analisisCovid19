import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# importar data
pd.set_option("display.max_columns", None)

co = pd.read_csv("data.csv")


#informacion columnas
# print(co.info())
# print(co.describe())

# manipulacion de datos
# cambiar tipo de date de fecha
co["dateRep"] = co["dateRep"].astype('datetime64[ns]')
# print(co.info())

# cambiar columnas a es
lista = [
    "fecha",
    "dia",
    "mes",
    "anio",
    "casos",
    "muertes",
    "pais",
    "codigo_pais",
    "pais_codigo",
    "poblacion",
    "continente",
    "casos_acumulados"
]
co.columns = lista
print(co.columns)

# eliminar columas ineccesarias
co.drop(["codigo_pais", "casos_acumulados"], axis=1, inplace=True)
print(co)

#comprobar nulos
co.isna().sum().sum()/len(co)
co.dropna(inplace=True)

#agrupacion datos de casos por paises
co_pais = co.groupby("pais")[["casos", "muertes"]].sum()
print(co_pais)
co_pais["realacion_mortalidad"] = co_pais["muertes"]/co_pais["casos"]
print(co_pais)

#visualizar datos

#grafica 1
datos = co_pais["realacion_mortalidad"].sort_values(ascending=False).head(15)
plt.figure(figsize=(10,5))
plt.bar(datos.index, datos)
plt.title("Top 15 paises Covid-19 relacion mortalidad")
plt.xlabel("Pais")
plt.ylabel("Mortalidad")
plt.xticks(rotation=15)
plt.show()

#grafica 2
datos2 = co_pais["casos"].sort_values(ascending=False).head(10)
plt.figure(figsize=(10,5))
plt.pie(datos2, labels=datos2.index, autopct='%.2f%%')
plt.show()

#grafica 3
datos3 = co_pais["muertes"].sort_values(ascending=False).head(10)
plt.figure(figsize=(10,5))
plt.bar(datos3.index, datos3)
plt.title("Top 10 paises muertes Covid-19 2020")
plt.xlabel("Paises")
plt.ylabel("Muertes")
plt.xticks(rotation=15)
plt.show()


#grafica 4
co_mes = co.groupby("mes")[["casos", "muertes"]].sum()
figura2 = plt.figure(figsize=(12,12))
grafica_1 = figura2.add_subplot(1, 2, 1)
grafica_2 = figura2.add_subplot(1, 2, 2)

#g1
grafica_1.plot(co_mes["casos"])
grafica_1.set_title("Covid-19 mes Covid-19 2020")
grafica_1.set_xlabel("Mes")
grafica_1.set_ylabel("Casos")

#g2
grafica_2.plot(co_mes["muertes"])
grafica_2.set_title("Muertes Covid-19 mes Covid-19 2020")
grafica_2.set_xlabel("Mes")
grafica_2.set_ylabel("muertes")
plt.show()

#grafica 5

#alemania
co_alemania = co[co.pais == "Germany"]
co_alemania = co_alemania.groupby("mes")["casos"].sum()
co_alemania = co_alemania.reset_index()

#reino_unido
co_reino_unido = co[co.pais == "United_Kingdom"]
co_reino_unido = co_reino_unido.groupby("mes")["casos"].sum()
co_reino_unido = co_reino_unido.reset_index()

#india
co_india = co[co.pais == "India"]
co_india = co_india.groupby("mes")["casos"].sum()
co_india = co_india.reset_index()

#italia
co_italia = co[co.pais == "Italy"]
co_italia = co_italia.groupby("mes")["casos"].sum()
co_italia = co_italia.reset_index()

# grafica 6
figura3 = plt.figure(figsize=(15,10))
grafica_pais_1 = figura3.add_subplot(2,2,1)
grafica_pais_2 = figura3.add_subplot(2,2,2)
grafica_pais_3 = figura3.add_subplot(2,2,3)
grafica_pais_4 = figura3.add_subplot(2,2,4)

#g1
grafica_pais_1.plot(co_alemania["mes"], co_alemania["casos"])
grafica_pais_1.set_title("Alemania Covid-19 mes Covid-19 2020")

#g2
grafica_pais_2.plot(co_reino_unido["mes"], co_reino_unido["casos"])
grafica_pais_2.set_title("Reino Unido Covid-19 mes Covid-19 2020")

#g3
grafica_pais_3.plot(co_india["mes"], co_india["casos"])
grafica_pais_3.set_title("India Covid-19 mes Covid-19 2020")

#g4
grafica_pais_4.plot(co_italia["mes"], co_italia["casos"])
grafica_pais_4.set_title("Italia Covid-19 mes Covid-19 2020")
plt.show()


"""
Anotaciones

- Mayor tasa de mortalidad: Yemene
- Mayor numero de casos: Estados Unidos, India, Brazil, Russia
- Mayor numero de muertes: Estados Unidos, Brazil, India, Mexico

Tendencias
# El numero total de casos aumento durante los primeros 10 meses, disminuyendo en noviembre
# Mientras que el numero total de muertes tuvo una disminucion en el mes de noviembre y volivio a sunir en junio 

- Se analizaron 4 paises (Reino Unido, ALemania, India, Italia)
 Donde se impusieron bloques en el mes de marzo, excepto en India
 Todos estos paises disminuyeron de casos despues del bloqueo.
"""