from sentence_transformers import SentenceTransformer


model_text = SentenceTransformer('all-mpnet-base-v2')

def vector(text):
    return model_text.encode(text)






































