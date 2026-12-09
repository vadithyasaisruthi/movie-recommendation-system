# Movie Recommendation System

A beginner-friendly content-based recommender using TF-IDF and cosine similarity. The included dataset contains 20 movies with manually prepared genre and description keywords for demonstration, not a production movie database.

## Run

```bash
pip install -r requirements.txt
python main.py --title Interstellar
streamlit run app.py
```

## Method
Combine genres and descriptions, transform text into TF-IDF vectors, calculate cosine similarity to the selected movie, exclude the selected movie and rank positive matches.

## Limitations
Similarity scores are not accuracy or probabilities. No user ratings or held-out relevance labels are included, so recommendation quality has not been quantitatively validated. The small catalog limits coverage.
