# Movie Recommender System

This repository implements a movie recommender system with AI-powered summaries. It combines semantic search using precomputed embeddings with an OpenAI-based summarizer and a Streamlit UI for interactive recommendations.

## What the solution does

- Accepts a user-provided movie description via a Streamlit UI.
- Uses precomputed sentence-transformer embeddings to find movies whose overviews are semantically similar to the input description.
- Uses an AI summarizer (GPT-4 via OpenAI API) to rewrite and expand short, engaging summaries for the top matched movies.
- Displays the recommendations and AI-generated summaries in the UI.

## Files in this repository

- `UI-Search.py`
  - Streamlit front-end. Lets users enter a movie description and sends it to the backend `/recommend` endpoint. Displays returned recommendations and summary fields such as `title`, `summary`, `score`, `crew`, `genre`, and `orig_lang` when available.

- `MovieRecommender-Api.py`
  - Flask backend exposing the `/recommend` endpoint. Receives a description, finds similar movies using `MovieRecommenderModel`, sends top matches to `AISummarizer`, and returns the summarizer's JSON response.

- `MovieRecommenderModel.py`
  - Loads movie metadata from `imdb_movies.csv` and precomputed overview vectors from `movie_overview_embeddings.npy`. Provides a method to compute similarity between a query description and movie overview embeddings and returns top-N matches.

- `AISummarizer.py`
  - Wraps calls to the OpenAI API to produce rich, 60–120 word summaries for each recommended movie. The summarizer expects a JSON array of objects with `title` and `overview` fields and returns a JSON array of objects with `title` and `summary` keys.
  - NOTE: The repository currently contains code that initializes an OpenAI client. For safety and best practice, do not commit or keep API keys in plaintext—use environment variables instead.

- `MovieRecommender-EmbeddingBuilder.ipynb`
  - Notebook used to generate embeddings for movie overviews with `sentence-transformers` (e.g., `all-MiniLM-L6-v2`) and save them to `movie_overview_embeddings.npy`.

- `imdb_movies.csv`
  - CSV dataset of movies including fields such as title, overview, genre, crew, language, etc.

- `movie_overview_embeddings.npy`
  - Numpy file containing vector embeddings for each movie overview (used for similarity search).

- `requirements.txt`
  - Python package requirements used by this project (Flask, Streamlit, pandas, numpy, sentence-transformers, etc.).

## High-level workflow

1. User types a movie description into the Streamlit app (`UI-Search.py`).
2. The Streamlit app POSTs that description to the Flask backend at `http://localhost:5000/recommend`.
3. The Flask API uses `MovieRecommenderModel` to find the top-N most similar movies via cosine similarity on precomputed embeddings.
4. The top matches (title + overview) are sent to `AISummarizer` which calls an LLM to rewrite and expand each overview into a 60–120 word summary.
5. The API returns the summarized recommendations to the UI, which displays them for the user.

## Quick setup and run (PowerShell)

1. Create and activate a virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r .\requirements.txt
```

3. (Optional) If you need to generate embeddings, open `MovieRecommender-EmbeddingBuilder.ipynb` and run the notebook. Or use a script that uses `sentence-transformers` to encode `imdb_movies.csv` overviews and save `movie_overview_embeddings.npy`.

4. Start the Flask API (the app binds to `localhost:5000` by default):

```powershell
python .\MovieRecommender-Api.py
```

5. In a separate terminal, start the Streamlit UI:

```powershell
streamlit run .\UI-Search.py
```

6. Open the Streamlit URL shown in the terminal (usually `http://localhost:8501`) and enter a description. The UI will call the API and show recommendations.

## Important notes and best practices

- OpenAI API Key: The repository contains an `AISummarizer.py` file that configures an OpenAI client. Do NOT hardcode API keys in source files. Instead, set an environment variable (for example `OPENAI_API_KEY`) and modify `AISummarizer` to read the key from the environment. Example (PowerShell):

```powershell
$env:OPENAI_API_KEY = 'your_key_here'
```

- Embeddings: If `movie_overview_embeddings.npy` is not present, generate it by running the embedding notebook or a script using `sentence-transformers`. The model used in the notebook is `all-MiniLM-L6-v2`.

- Localhost ports: The Flask app expects to be reachable at `http://localhost:5000`. If you change the Flask port or host, update `UI-Search.py` accordingly.

- Security & costs: Calling the OpenAI API incurs cost. Consider using smaller models or caching summarizer outputs for repeated requests.

## Troubleshooting

- If the Streamlit UI shows 'Request error', check that the Flask API is running and reachable at `http://localhost:5000/recommend`.
- If no recommendations appear, ensure `movie_overview_embeddings.npy` and `imdb_movies.csv` are present and matched to the same indexing order.
- If the summarizer fails, ensure your OpenAI key is valid, environment variable is set, and you have network access.

## Summary (short)

This project provides a small end-to-end recommender: a Streamlit UI, a Flask API that performs semantic search using precomputed sentence-transformer embeddings, and an LLM-based summarizer to return user-friendly summaries of recommended movies.

---

If you want, I can also:
- Update `AISummarizer.py` to read the OpenAI API key from an environment variable and remove any embedded secrets.
- Add a small script to regenerate embeddings from `imdb_movies.csv` so running the notebook isn't required.
- Add unit tests or a basic health-check endpoint for the API.

Tell me which of these you'd like next and I'll proceed.
