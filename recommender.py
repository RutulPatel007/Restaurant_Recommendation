import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

class RestaurantRecommender:
    def __init__(self, data_path: str):
        """
        Initialize the restaurant recommender system
        :param data_path: path to Zomato dataset CSV
        """
        self.data_path = data_path
        self.df = None
        self.tfidf_matrix = None
        self.similarity_matrix = None
        self.indices = None
        self._load_and_prepare_data()
        self._build_model()

    def _load_and_prepare_data(self):
        """Load and preprocess dataset."""
        df = pd.read_csv(self.data_path)

        # Drop unnecessary columns
        df = df.drop(['url', 'dish_liked', 'phone'], axis=1)

        # Drop duplicates and NaN values
        df.drop_duplicates(inplace=True)
        df.dropna(how='any', inplace=True)

        # Clean up column names
        df = df.rename(columns={
            'approx_cost(for two people)': 'cost',
            'listed_in(type)': 'type',
            'listed_in(city)': 'city'
        })

        # Cost cleanup
        df['cost'] = df['cost'].astype(str).apply(lambda x: x.replace(',', '.')).astype(float)

        # Ratings cleanup
        df = df.loc[df.rate != 'NEW']
        df = df.loc[df.rate != '-'].reset_index(drop=True)
        df['rate'] = df['rate'].apply(lambda x: str(x).replace('/5', '')).astype(float)

        # Ensure restaurant names are properly capitalized
        df['name'] = df['name'].apply(lambda x: str(x).title())

        # Fill missing review text
        df['reviews_list'] = df['reviews_list'].fillna("")

        self.df = df

    def _build_model(self):
        """Build TF-IDF matrix and cosine similarity for recommendations."""
        # Combine reviews and cuisines as features
        self.df['combined_features'] = self.df['reviews_list'] + " " + self.df['cuisines']

        tfidf = TfidfVectorizer(stop_words='english')
        self.tfidf_matrix = tfidf.fit_transform(self.df['combined_features'])

        # Compute cosine similarity
        self.similarity_matrix = linear_kernel(self.tfidf_matrix, self.tfidf_matrix)

        # Create reverse index for fast lookup
        self.indices = pd.Series(self.df.index, index=self.df['name']).drop_duplicates()

    def recommend(self, restaurant_name: str, top_n: int = 10):
        """
        Recommend similar restaurants based on restaurant name.
        :param restaurant_name: Name of the restaurant
        :param top_n: Number of recommendations
        :return: DataFrame of top recommended restaurants
        """
        if restaurant_name not in self.indices:
            raise ValueError(f"Restaurant '{restaurant_name}' not found in dataset!")

        idx = self.indices[restaurant_name]

        # Get similarity scores
        sim_scores = list(enumerate(self.similarity_matrix[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

        # Exclude the restaurant itself
        sim_scores = sim_scores[1:top_n + 1]

        restaurant_indices = [i[0] for i in sim_scores]
        return self.df.iloc[restaurant_indices][['name', 'cuisines', 'location', 'rate', 'cost']]