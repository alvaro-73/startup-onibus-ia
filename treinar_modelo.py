import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

# Carrega histórico
dados = pd.read_csv("historico.csv")

# Usa apenas latitude e longitude
X = dados[["lat", "lng"]]

# Treina a IA
modelo = IsolationForest(
    contamination=0.05,
    random_state=42
)

modelo.fit(X)

# Salva modelo treinado
joblib.dump(modelo, "modelo.pkl")

print("IA treinada com sucesso!")