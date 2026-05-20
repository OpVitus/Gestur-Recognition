import os

import pandas as pd
import matplotlib.pyplot as plt


def plotOne(filepath):
    df = pd.read_csv(filepath, delimiter=';')

    x = df.iloc[:, 0]
    y_columns = df.columns[3:-1]

    plt.figure(figsize=(10, 6))

    for col in y_columns:
        plt.plot(x, df[col], label=col)

    plt.title(df['spellName'][0])
    plt.xlabel(df.columns[0])
    plt.ylabel('Values')
    plt.legend()

    plt.show()


if __name__ == '__main__':
    plotOne('recordings/recording-20240527-121236.csv')
