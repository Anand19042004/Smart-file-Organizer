import os
from reader import read_file
from vectorize import vector
from similar import cosine

def build_index(folder):
    index = {}

    for root, _, files in os.walk(folder):
        for file in files:
            path = os.path.join(root, file)
            text = read_file(path)

            if not text:
                continue

            index[path] = vector(text)

    return index

def search_file(query, index):
    q_vec = vector(query)
    scores = []

    for path, f_vec in index.items():
        score = cosine(q_vec, f_vec)
        scores.append((path, score))

    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[:5]






