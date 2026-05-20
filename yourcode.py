# IMPORTANT: Please make all your changes to this file
import pickle

import numpy as np
import pandas as pd
from random import randrange

from sklearn.preprocessing import StandardScaler

spellname1 = "Heber"
spellname2 = "Slap"
spellname3 = "Kreis"


def process_spell(pandas_df: pd.DataFrame):

    print("Incoming Dataframe:")
    print(pandas_df.head(5))

    all_sequences = []
    columns_data = ['accX', 'accY', 'accZ', 'gyroX', 'gyroY', 'gyroZ']

    processingData = pandas_df[columns_data]

    processingData = processingData.dropna()

    scaler = StandardScaler()
    normalized_data = scaler.fit_transform(processingData)

    all_sequences.append(normalized_data)

    result_arr = []

    for seq in all_sequences:
        l = len(seq)
        while l <= 40:
            seq = np.append(seq, [0, 0, 0, 0, 0, 0])
            l += 1
        result_arr.append(seq)

    combined_padded_sequences = np.vstack(result_arr)

    loaded_model = pickle.load(open('knnpickle_file', 'rb'))
    result = loaded_model.predict(combined_padded_sequences)

    if result == 'Heber':
        predicted_spell = 1
    elif result == 'Slap':
        predicted_spell = 2
    elif result == 'Kreis':
        predicted_spell = 3

    return (predicted_spell, get_spellname(predicted_spell))


def get_spellname(id):
    if id == 1:
        return spellname1
    if id == 2:
        return spellname2
    if id == 3:
        return spellname3
    return "Unknown Spell"
