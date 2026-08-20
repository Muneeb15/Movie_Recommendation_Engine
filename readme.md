# CineMatch AI

CineMatch AI is a content-based movie recommendation app built with Streamlit. It uses the TMDB 5000 Movies and Credits datasets to compare movies by their overview, genres, keywords, leading cast, and director, then returns the five most similar titles with posters from TMDB.

## Project Structure

```text
movie reccomendation/
|-- datasets/
|   |-- tmdb_5000_movies.csv
|   `-- tmdb_5000_credits.csv
|-- notebook/
|   |-- movie_recommender.ipynb
|   |-- movie_list.pkl
|   |-- similarity.pkl
|   |-- app.py
|   |-- run_app.bat
|   `-- .streamlit/config.toml
|-- requirements.txt
`-- readme.md
```

`movie_recommender.ipynb` prepares the datasets and creates the two pickle files used by `app.py`. The pickle files are tracked with Git LFS, so the app can be run without rebuilding the model after cloning.

## Requirements

- Python 3.10 or newer
- Git LFS, required for the large `similarity.pkl` model file
- Internet access when loading recommendation posters from TMDB
- A TMDB API key for poster requests

Install the Python dependencies from the project root:

```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

After cloning, download the Git LFS model files:

```powershell
git lfs install
git lfs pull
```

On Windows PowerShell, execution-policy restrictions may require activating the environment with:

```powershell
.venv\\Scripts\\python.exe -m pip install -r requirements.txt
```

## Run The App

The app expects its working directory to be `notebook`, because the pickle files are stored there. Start it from that directory:

```powershell
Set-Location notebook
streamlit run app.py
```

The included `run_app.bat` opens `http://localhost:8501` and starts the same command. If port 8501 is already in use, stop the existing Streamlit process or start the app with another port:

```powershell
streamlit run app.py --server.port 8502
```

## Rebuild The Recommendation Model

1. Open `notebook/movie_recommender.ipynb` in VS Code or Jupyter.
2. Run the cells in order from the `notebook` directory so the dataset paths resolve correctly.
3. The final cells write `movie_list.pkl` and `similarity.pkl` into `notebook/`.
4. Start the app again with `streamlit run app.py` from `notebook/`.

The notebook merges both CSV files on `title`, extracts structured metadata with `ast.literal_eval`, stems the combined tags with NLTK's `PorterStemmer`, vectorizes them with `CountVectorizer`, and calculates cosine similarity.

## TMDB Poster API

`app.py` requests poster metadata from the TMDB API. Create a local `.env` file in the project root with `TMDB_API_KEY=your_key_here`. The `.env` file is ignored by Git and must never be committed. A production deployment should use environment variables or Streamlit secrets.

If TMDB is unavailable or a movie has no poster, the recommendation titles still appear without poster images.

## Data

The CSV files are the TMDB 5000 Movies and Credits datasets. They contain movie metadata and cast/crew information used to build the similarity model. The recommendation results are content-based; the project does not use user ratings or collaborative filtering.
