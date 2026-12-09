from pathlib import Path
import argparse
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class Recommender:
    def __init__(self, path=Path(__file__).with_name('movies.csv')):
        self.movies = pd.read_csv(path).dropna(subset=['title']).reset_index(drop=True)
        text = self.movies['genres'].fillna('') + ' ' + self.movies['description'].fillna('')
        self.features = TfidfVectorizer(stop_words='english').fit_transform(text)

    def recommend(self, title, k=5):
        matches = self.movies.index[self.movies.title.str.casefold() == title.casefold()]
        if len(matches) == 0:
            raise ValueError('Unknown movie: ' + title)
        i = matches[0]
        scores = cosine_similarity(self.features[i], self.features).ravel()
        indices = sorted((j for j in range(len(scores)) if j != i and scores[j] > 0), key=lambda j: (-scores[j], j))[:k]
        result = self.movies.loc[indices, ['title', 'genres']].copy()
        result['similarity'] = scores[indices]
        return result

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--title', default='Interstellar')
    parser.add_argument('--top', type=int, default=5)
    args = parser.parse_args()
    result = Recommender().recommend(args.title, max(0,args.top))
    output = f'Recommendations for {args.title}\n' + result.to_string(index=False)
    print(output)
    Path('results.txt').write_text(output + '\n', encoding='utf-8')
