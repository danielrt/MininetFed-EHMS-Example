import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("server_output/learning_curve.csv")

plt.plot(df["round"], df["f1"], marker="o", label="F1")
plt.xlabel("Rodada")
plt.ylabel("Métrica")
plt.title("Curva de Aprendizado")
plt.legend()
plt.grid(True)
plt.show()