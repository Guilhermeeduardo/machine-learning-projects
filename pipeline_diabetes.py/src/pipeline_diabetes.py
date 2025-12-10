import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
dados=pd.read_csv('C:/Users/Guilherme/Desktop/machine learning python/pipeline_diabetes.py/data/diabetes.csv')
target_column = 'Outcome'
x=dados.drop(target_column,axis=1)
y=dados[target_column]
x_treino, x_teste, y_treino, y_teste = train_test_split(x, y, test_size=0.3, random_state=42)
modelo = RandomForestClassifier(n_estimators=100, random_state=42)
modelo.fit(x_treino,y_treino)
resultado=modelo.score(x_treino,y_treino)
previsoes=modelo.predict(x_treino)


exemplo_real = x_teste.iloc[0:1]  # Primeiro paciente do conjunto de teste
previsao_exemplo = modelo.predict(exemplo_real)
probabilidade_exemplo = modelo.predict_proba(exemplo_real)

#previsao para todos os dados
previsoes_teste = modelo.predict(x_teste)
probabilidades_teste = modelo.predict_proba(x_teste)


print(f"Paciente real do dataset:")
print(exemplo_real)
print(f"\nPrevisão: {'Tem diabetes' if previsao_exemplo[0] == 1 else 'Não tem diabetes'}")
print(f"Probabilidade: {probabilidade_exemplo[0][1]:.2%} de ter diabetes")
print(f"Valor real: {'Tem diabetes' if y_teste.iloc[0] == 1 else 'Não tem diabetes'}")
print(f"Acurácia do modelo no conjunto de treino: {resultado:.2%}")

