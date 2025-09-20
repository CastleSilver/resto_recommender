import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class ContentBasedRecommender:
    def __init__(self, data_path):
        self.elements = [
            'terrace', 'drinking', 'meal', 'lunch', 'dinner',
            'cost_effective', 'classy', 'mood', 'noisy', 'quiet', 'real_local'
        ]
        self.restos_data = pd.read_csv(data_path)
        self._preprocess()
        self._vectorize()

    def _preprocess(self):
        for i in range(len(self.restos_data)):
            try:
                self.restos_data.loc[i, 'etc'] = self.restos_data.loc[i, 'etc'].replace(' ', '').replace(',', ' ')
            except:
                self.restos_data.loc[i, 'etc'] = ''
            for element in self.elements:
                if self.restos_data.loc[i, element] == 'NaN':
                    continue
                elif self.restos_data.loc[i, element] >= 1:
                    self.restos_data.loc[i, 'etc'] += ' ' + element

    def _vectorize(self):
        count_vect = CountVectorizer(min_df=1, ngram_range=(1, 2))
        self.cat_mat = count_vect.fit_transform(self.restos_data['etc'])
        self.cat_sim = cosine_similarity(self.cat_mat, self.cat_mat)

    def recommend(self, resto_name, top_n=10):
        df = self.restos_data.copy()
        title_resto = df[df['resto_name'] == resto_name]
        if title_resto.empty:
            return []
        title_index = title_resto.index.values
        df["similarity"] = self.cat_sim[title_index, :].reshape(-1, 1)
        temp = df.sort_values(by="similarity", ascending=False)
        final_index = temp.index.values[:top_n]
        return df.iloc[final_index].to_dict(orient="records")