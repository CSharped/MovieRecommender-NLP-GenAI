import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer
    
class MovieRecommenderModel:
    def __init__(self, embedding_model, movies_csv):
        #load embedding model and movies dataframe
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.embedding_model = np.load(embedding_model)
        self.movies_df = pd.read_csv(movies_csv)

    
    def find_movies_by_description(self, description, top_n=5):
        description_embedding = self.model.encode([description], convert_to_numpy=True)
        similarity_scores = cosine_similarity(description_embedding, self.embedding_model)[0]
        similarity_scores = list(enumerate(similarity_scores))
        similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)
        similar_movies_indices = [i[0] for i in similarity_scores[:top_n]]
        return self.movies_df.iloc[similar_movies_indices]