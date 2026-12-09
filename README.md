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
## Experimental Results

The recommendation system was evaluated using two selected movies to demonstrate content-based similarity ranking.

### Recommendations for Interstellar

| Recommended Movie | Cosine Similarity |
|---|---:|
| Gravity | 0.465927 |
| The Martian | 0.405303 |
| The Grand Budapest Hotel | 0.224636 |
| Arrival | 0.209630 |
| The Lion King | 0.190242 |

### Recommendations for Iron Man

| Recommended Movie | Cosine Similarity |
|---|---:|
| The Avengers | 0.346217 |
| The Matrix | 0.248149 |
| Inception | 0.202164 |
| Arrival | 0.180443 |
| The Martian | 0.177046 |

### Results and Discussion

The system successfully generates ranked movie recommendations using TF-IDF features and cosine similarity. Movies with similar genres and descriptions generally receive higher similarity scores.

### Limitations

- The current implementation uses a small sample dataset.
- Some recommendations may be less relevant due to overlapping keywords.
- User ratings and viewing history are not considered.
- Similarity scores do not represent prediction accuracy.

### Future Improvements

- Integrate a larger movie dataset.
- Incorporate collaborative filtering.
- Explore semantic embeddings for improved recommendations.
- Introduce personalized recommendations based on user preferences.

## Limitations
Similarity scores are not accuracy or probabilities. No user ratings or held-out relevance labels are included, so recommendation quality has not been quantitatively validated. The small catalog limits coverage.
