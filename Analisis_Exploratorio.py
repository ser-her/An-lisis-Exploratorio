import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('streaming_platform.csv')
df.info()
df.head()

#horas vs edad
plt.Figure(figsize=(6,4))
plt.scatter(data=df, x="hours_watched_per_week", y="age")
plt.title("hours_watched_per_week vs age")
plt.xlabel("hours_watched_per_week")
plt.ylabel("age")
plt.show()

#dispositivo vs numero de horas
plt.Figure(figsize=(6,4))
plt.scatter(data=df, x="device_type", y="number_of_sessions")
plt.title("device_type vs number_of_sessions")
plt.xlabel("device_type")
plt.ylabel("number_of_sessions")
plt.show()

#edad vs genero
plt.Figure(figsize=(6,4))
plt.scatter(data=df, x="age", y="favorite_genre")
plt.title("age vs favorite_genre")
plt.xlabel("age")
plt.ylabel("favorite_genre")
plt.show()

#Pearson para las 3
Pearson_estudio_hours = df['hours_watched_per_week'].corr(df['age'], method='pearson')
Pearson_device_type = df['device_type'].corr(df['number_of_sessions'], method='pearson')
Pearson_generoedad = df['age'].corr(df['favorite_genre'], method='pearson')
print("Pearson: \n")
print("Horas miradas vs edad:",Pearson_estudio_hours)
print("Dispositivo vs horas de sesion:",Pearson_device_type)
print("genero vs edad ",Pearson_generoedad)   


numeric_df= df.select_dtypes(include="number")
corr_matrix= numeric_df.corr(method="pearson")
corr_matrix

numeric_df = df.select_dtypes(include ="number")
corr_matrix = numeric_df.corr(method="pearson")
corr_matrix

plt.figure(figsize=(8,6))
plt.imshow(corr_matrix, cmap="coolwarm", vmin =-1, vmax=1)
plt.colorbar(label="coeficiente de correlacion")

for i in range(len(corr_matrix)):
    for j in range(len(corr_matrix)):
        plt.text(j, i, f"{corr_matrix.iloc[i, j]:.2f}", ha="center", va="center", color="black")
        

plt.xticks(range(len(corr_matrix)), corr_matrix.columns, rotation=45)
plt.yticks(range(len(corr_matrix)), corr_matrix.columns)
plt.title("Matriz de correlacion con valores")
plt.show()
        
        