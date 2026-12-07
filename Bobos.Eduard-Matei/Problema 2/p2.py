from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

X = len("Eduard-Matei")   # 12
Y = len("Bobos")         # 5

CSV = Path(__file__).with_name("data.csv")


def load():
    return pd.read_csv(CSV)   

def grafic_toate(df):
    fig, ax = plt.subplots(figsize=(11, 5))
    for col in ["Durata", "Puls", "MaxPuls"]:
        ax.plot(df.index, df[col], label=col)
    ax.set_xlabel("Index rand")
    ax.set_ylabel("Durata / Puls / MaxPuls")

    # A doua axa Y pentru Calorii (valori mult mai mari decat restul)
    ax2 = ax.twinx()
    ax2.plot(df.index, df["Calorii"], color="C3", label="Calorii")
    ax2.set_ylabel("Calorii")

    linii = ax.get_lines() + ax2.get_lines()
    ax.legend(linii, [l.get_label() for l in linii], loc="upper left")
    ax.set_title("Graficul 1 - Toate valorile")
    ax.grid(True)
    return fig


def grafic_primele(df):
    df_x = df[["Durata", "Puls", "Calorii"]].head(X)
    fig, ax = plt.subplots(figsize=(11, 5))
    df_x.plot(ax=ax)
    ax.set_title(f"Graficul 2 - Primele {X} valori")
    ax.set_xlabel("Index rand")
    ax.grid(True)
    return fig


def grafic_ultimele(df):
    # X % 6 == 0 -> negru, rosu, marker cerc
    df_y = df[["Durata", "Puls"]].tail(Y)
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(df_y.index, df_y["Durata"], color="black", marker="o", label="Durata")
    ax.plot(df_y.index, df_y["Puls"], color="red", marker="o", label="Puls")
    ax.set_xticks(df_y.index)
    ax.set_title(f"Graficul 3 - Ultimele {Y} valori")
    ax.set_xlabel("Index rand")
    ax.legend()
    ax.grid(True)
    return fig


def main():
    df = load()
    print(df.to_string())
    grafic_toate(df)
    grafic_primele(df)
    grafic_ultimele(df)
    plt.show()


if __name__ == "__main__":
    main()