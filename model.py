# Machine learning model for sentiment analysis
import pandas as pd
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import GaussianNB

class SentimentModel:
    def __init__(self, dataset_path='Restaurant_Reviews.tsv'):
        self.dataset_path = dataset_path
        self.cv = CountVectorizer(max_features=1500)
        self.classifier = GaussianNB()
        self.ps = PorterStemmer()
        self.all_stopwords = stopwords.words('english')
        self.all_stopwords.remove('not')

    def train(self):
        dataset = pd.read_csv(self.dataset_path, delimiter='\\t', quoting=3)
        corpus = []
        for i in range(dataset.shape[0]):
            review = re.sub('[^a-zA-Z]', ' ', dataset['Review'][i])
            review = review.lower().split()
            review = [self.ps.stem(word) for word in review if not word in set(self.all_stopwords)]
            review = ' '.join(review)
            corpus.append(review)

        X = self.cv.fit_transform(corpus).toarray()
        y = dataset.iloc[:, -1].values
        self.classifier.fit(X, y)

    def predict(self, review_text):
        review = re.sub('[^a-zA-Z]', ' ', review_text)
        review = review.lower().split()
        review = [self.ps.stem(word) for word in review if not word in set(self.all_stopwords)]
        review = ' '.join(review)
        X = self.cv.transform([review]).toarray()
        prediction = self.classifier.predict(X)
        return prediction[0]
