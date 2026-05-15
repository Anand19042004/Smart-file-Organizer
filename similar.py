import os
import numpy as np
from reader import read_file
from vectorize import vector

vect_files = {}
vect_folder = {}
final = {}

def cosine(vec1, vec2):
    return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))

def sim(unsort, sort):
    for file in os.listdir(unsort):
        path = os.path.join(unsort, file)
        text = read_file(path)
        if text is None:
            print("Skipping unsupported file:", path)
            continue
        vect_files[path] = vector(text)
        
    for f in os.listdir(sort):
        folder_path = os.path.join(sort, f)
        vect = vector(f)
        vect_folder[folder_path] = vect

    for file_p, file_v in vect_files.items():
        best_score = -1
        best_folder = None

        for folder_p, folder_v in vect_folder.items():
            plot = cosine(file_v, folder_v)

            if plot > best_score:
                best_score = plot
                best_folder = folder_p

        if best_score < 0.5:
            best_folder = "uncertain"

        final[file_p] = best_folder

    return final
 
 
      






