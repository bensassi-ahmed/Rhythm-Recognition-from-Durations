# -*- coding: utf-8 -*-
"""
Created on Sat Apr 23 06:13:37 2022

@author: Ahmed Ben Sassi
"""

import json
import os
import numpy as np
import pandas as pd


# extraction des informations à partir du nom du fichier
def extract(fichier):
    split = fichier.split('--')
    return split[0], split[2]


# création et enregistrement des dictionnaires des maqams et des rythmes
def creation_dic():
    # variables maqam et rythme
    liste_maqam = []
    liste_rythme = []
    maqam = {}
    rythme = {}
    # création des listes
    for path, subdirs, files in os.walk('symbtr_dataset'):
        for file in files:
            m, r = extract(file)
            liste_maqam.append(m)
            liste_rythme.append(r)

    # création des dictionnaires
    for i, symbol in enumerate(liste_maqam):
        maqam[symbol] = i

    for i, symbol in enumerate(liste_rythme):
        rythme[symbol] = i

    # enregistrement des dictionnaires dans un fichier json
    with open('maqam.json', "w") as fp:
        json.dump(maqam, fp, indent=4)

    with open('rythme.json', "w") as fp:
        json.dump(rythme, fp, indent=4)


# donne le rythme et le mode à partir du nom du fichier
def get_code(fichier, nom):
    f = open(fichier + '.json')
    data = json.load(f)
    return data[nom]


def load_data(file_name):
    data = np.loadtxt(file_name, delimiter="\t")
    y = data[:, -1]
    x = data[:, :-1]
    return x.astype(int), y.astype(int)


def clean_data_text(data_text="symbtr_dataset"):
    for path, subdirs, files in os.walk(data_text):
        for file in files:
            # lire et supprimer les valeurs manquantes
            text_data = pd.read_csv(os.path.join(path, file), sep='\t', lineterminator='\r')
            text_data = text_data.dropna(axis=0, how='all', subset='Ms')
            text_data = text_data[text_data['Ms'] != 0]
            # création de la liste et enregistrement
            duration_values = np.reshape(text_data["Ms"].values, (len(text_data["Ms"]), 1))
            np.savetxt("data/" + file, duration_values.T, delimiter='\t')


# Création du dataset à partir de la collection Symbtr
# La forme : [série de durée][code du rythme]
def creation_dataset():
    data_list = []
    for path, subdirs, files in os.walk('data'):
        for file in files:
            # code du rythme
            _, rythme = extract(file)
            code_rythme = get_code("rythme", rythme)
            # la série des durées
            serie_duree = np.loadtxt(os.path.join(path, file), dtype=int)
            if len(serie_duree) >= 100:  # la moyenne des longeur (à optimiser)
                serie_duree = serie_duree[:99]
                serie_final = np.append(serie_duree, code_rythme)
                # ajout à la liste
                data_list.append(serie_final)
    # création et enregistrement du dataframe
    data_array = np.array(data_list)
    np.savetxt('data_set.txt', data_array, delimiter='\t')


def correct_rhythm_code(dataset_path):
    x, y = load_data(dataset_path)
    unique_values = np.unique(y)
    list_y = []
    for element in y:
        list_y.append(np.where(unique_values == element)[0][0])
    y = np.array(list_y)
    y = y.reshape(y.shape[0], 1)
    print(y)
    np.savetxt('new_data_set.txt', np.concatenate((x, y), axis=1), delimiter='\t')


def sequence_data(data_path, length):
    data_list = []
    for path, subdirs, files in os.walk(data_path):
        for file in files:
            # code du rythme
            _, rythme = extract(file)
            code_rythme = get_code("rythme", rythme)
            # la série des durées
            serie_duree = np.loadtxt(os.path.join(path, file))
            if len(serie_duree) >= length:
                for i in range(0, len(serie_duree), length):
                    sequence = serie_duree[i:i + length]
                    if len(sequence) >= length:
                        f = np.append(sequence, code_rythme)
                        data_list.append(f)

    # création et enregistrement du dataframe
    data_array = np.array(data_list)
    np.savetxt('data_set.txt', data_array, delimiter='\t')


def select_most_occurrence(dataset, occurence=10):
    x, y = load_data(dataset)
    rhythm_occurence = []
    unique_rhythm = np.unique(y)
    for u in unique_rhythm:
        b = np.append(u, np.count_nonzero(y == u))
        rhythm_occurence.append(b)
    rhythm_array = np.array(rhythm_occurence)
    ra = rhythm_array[rhythm_array[:, 1].argsort()]
    y = y.reshape(y.shape[0], 1)
    z = np.concatenate((x, y), axis=1)
    print(ra)

    c = z[z[:, -1] == 71]
    d = z[z[:, -1] == 86]
    e = z[z[:, -1] == 83]
    f = z[z[:, -1] == 81]
    g = z[z[:, -1] == 82]

    F = np.concatenate((c[0:3100, :],
                        d[0:3100, :],
                        e[0:3100, :],
                        f[0:3100, :],
                        g[0:3100, :]),
                       axis=0)
    np.savetxt('best_data_set.txt', F, delimiter='\t')


if __name__ == "__main__":
    # creation_dic()
    # clean_data_text()
    # creation_dataset()
    #sequence_data("data", length=16)
    #correct_rhythm_code('data_set.txt')
    #select_most_occurrence("new_data_set.txt", occurence=4)
    correct_rhythm_code('best_data_set.txt')
