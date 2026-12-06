import pandas as pd
import matplotlib.pyplot as plt

X = len("VladBogdan")  # 10 -> toate prenumele (Vlad + Bogdan)
Y = len("Rosu")        # 4  -> numele de familie


def main():
    df = pd.read_csv("data.csv")
    print(df.to_string())

    # Graficul 1: toate valorile, toate coloanele
    plt.figure(figsize=(10, 5))
    for col in ["Durata", "Puls", "MaxPuls", "Calorii"]:
        plt.plot(df.index, df[col], label=col)
    plt.title("Graficul 1 - Toate valorile")
    plt.xlabel("Index")
    plt.ylabel("Valoare")
    plt.legend()
    plt.grid(True)

    # Graficul 2: primele X valori (Durata, Puls, Calorii)
    df_x = df[["Durata", "Puls", "Calorii"]].head(X)
    plt.figure(figsize=(10, 5))
    for col in df_x.columns:
        plt.plot(df_x.index, df_x[col], label=col)
    plt.title(f"Graficul 2 - Primele {X} valori")
    plt.xlabel("Index")
    plt.ylabel("Valoare")
    plt.legend()
    plt.grid(True)

    # Graficul 3: ultimele Y valori (Durata, Puls)
    # X % 6 == 4 -> oranj + albastru, marker punct
    df_y = df[["Durata", "Puls"]].tail(Y)
    plt.figure(figsize=(10, 5))
    plt.plot(df_y.index, df_y["Durata"], color="orange", marker=".", label="Durata")
    plt.plot(df_y.index, df_y["Puls"], color="blue", marker=".", label="Puls")
    plt.title(f"Graficul 3 - Ultimele {Y} valori")
    plt.xlabel("Index")
    plt.ylabel("Valoare")
    plt.legend()
    plt.grid(True)

    plt.show()


if __name__ == "__main__":
    main()
