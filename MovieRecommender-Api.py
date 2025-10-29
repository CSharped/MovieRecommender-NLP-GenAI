from flask import Flask, request, jsonify
import json
from AISummarizer import AISummarizer
from MovieRecommenderModel import MovieRecommenderModel
import time
import unicodedata

app = Flask(__name__)
model = MovieRecommenderModel(
    embedding_model="movie_overview_embeddings.npy",
    movies_csv="imdb_movies.csv"
)
aiSummarizer = AISummarizer()


@app.route('/recommend', methods=['POST'])
def recommend_movies():
    #capture time take for find_movies_by_description method
    start_time = time.time()
    top_n_similar_movies = model.find_movies_by_description(
        description=request.json['description'],
        top_n=5
    )

    print("Time taken to find similar movies: %s seconds" % (time.time() - start_time))
    
    # Convert DataFrame to list of dicts for JSON serialization
    movies_input_json = top_n_similar_movies[['orig_title', 'overview']].rename(
        columns={'orig_title': 'title'}
    ).to_dict('records')
    
    print("Movies Input JSON:", movies_input_json)
    # Get the JSON string response from AI Summarizer
    summarized_response = aiSummarizer.summarize1(movies_input_json)
    
    try:
        # Parse the JSON string response into Python objects
        if isinstance(summarized_response, str):
            summarized_movies = json.loads(summarized_response)
        else:
            summarized_movies = summarized_response
            
        # Ensure summarized_movies is a list
        if not isinstance(summarized_movies, list):
            summarized_movies = [summarized_movies]
            
        # Add additional movie information
        for movie in summarized_movies:
            if isinstance(movie, dict) and 'title' in movie:
                # Normalize strings for comparison
                movie_title = unicodedata.normalize('NFKC', movie['title'].strip())
                matching_movies = top_n_similar_movies[
                    top_n_similar_movies['orig_title'].str.strip().apply(lambda x: unicodedata.normalize('NFKC', x)) == 
                    movie_title
                ]
                if not matching_movies.empty:
                    movie_data = matching_movies.iloc[0].to_dict()
                    # Add all columns except overview
                    for key, value in movie_data.items():
                        if key != 'overview':
                            movie[key] = value
    except Exception as e:
        print(f"Error processing summarized response: {e}")
        summarized_movies = []  # Fallback to empty list in case of error
    return jsonify(summarized_movies)

if __name__ == '__main__':
    app.run(debug=True)