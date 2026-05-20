import os
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler


# In dieser Funktion werden alle CSV dateien aus einem Ordner geladen und auf eine angegebene maximal länge gepadded.
# Die Methode bekommt den Ordner angegeben, in dem die Dateien liegen.
# Das übergebene arr ist eine Liste mit den Datei namen welche verarbeitet werden.
def collectAndPadData(folder, arr, max_length):
    all_sequences = []
    for file_path in arr:

        df = pd.read_csv(folder + file_path, delimiter=';')

        columns_data = ['accX', 'accY', 'accZ', 'gyroX', 'gyroY', 'gyroZ']

        processingData = df[columns_data]

        processingData = processingData.dropna()

        scaler = StandardScaler()
        normalized_data = scaler.fit_transform(processingData)

        # Append the sequences from this file to the list
        all_sequences.append(normalized_data)

    result_arr = []

    # Pad sequences to the same length
    for seq in all_sequences:
        # Using len outside cause who knows why python does what it does..
        l = len(seq)
        while l <= max_length:
            seq = np.append(seq, [0, 0, 0, 0, 0, 0])
            l += 1
        result_arr.append(seq)
    # Convert the list of padded sequences into a single numpy array
    combined_padded_sequences = np.vstack(result_arr)

    return combined_padded_sequences

# Die Methode such die Maximallänge unter allen Gesten raus und gibt diese zurück. 
def getMaxLength(folder, arr):
    all_sequences = []
    for file in arr:
        df = pd.read_csv(folder + file, delimiter=';')

        columns_data = ['accX', 'accY', 'accZ', 'gyroX', 'gyroY', 'gyroZ']

        processingData = df[columns_data]

        processingData = processingData.dropna()

        scaler = StandardScaler()
        normalized_data = scaler.fit_transform(processingData)

        # Append the sequences from this file to the list
        all_sequences.append(normalized_data)

    # Find the maximum sequence length across all files
    max_length = max([seq.shape[0] for seq in all_sequences])

    return max_length

# Preprocessing für eine einzelne File
def getDataFromFile(filepath):
    df = pd.read_csv(filepath, delimiter=';')

    columns_data = ['accX', 'accY', 'accZ', 'gyroX', 'gyroY', 'gyroZ']

    processingData = df[columns_data]
    print(processingData)
    processingData = processingData.dropna()

    scaler = StandardScaler()
    normalized_data = scaler.fit_transform(processingData)

    return normalized_data

# Funktion holt sich das Label einer File
def getLabelFromFile(filepath):
    df = pd.read_csv(filepath, delimiter=';')

    processingLabel = df['spellName']
    processingLabel = processingLabel[0:1]
    processingLabel = processingLabel.values
    return processingLabel


# Die Funktion holt sich alle Labels von einem Ordner.
def getLabelsFromFolder(folder, arr):
    label_list = []

    for label in arr:
        label_list.append(getLabelFromFile(folder + label))

    return np.array(label_list).reshape(-1)


if __name__ == '__main__':
    files = [f for f in os.listdir('recordings')]
    label_array = getLabelsFromFolder('recordings/', files)
    # print(getDataFromFile('recordings/recording-20240529-114137.csv'))
    data = collectAndPadData('recordings/', files)
    print(data[45])