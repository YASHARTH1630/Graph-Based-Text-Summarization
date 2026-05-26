import networkx as nx
import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from nltk.tokenize import sent_tokenize

from utils import preprocess_text


def generate_summary(text, num_sentences=3):

    # Sentence tokenize
    sentences = sent_tokenize(text)

    # Preprocess
    clean_sentences = preprocess_text(sentences)
    print(clean_sentences)
    # TF-IDF
    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(clean_sentences)

    # Similarity matrix
    similarity_matrix = cosine_similarity(vectors)

    np.fill_diagonal(similarity_matrix, 0)

    # Graph
    graph = nx.from_numpy_array(similarity_matrix)

    # PageRank
    scores = nx.pagerank(graph)

    ranked = [(scores[i], i, s)
              for i, s in enumerate(sentences)]

    top_sentences = sorted(
        ranked,
        reverse=True
    )[:num_sentences]

    # Original order
    top_sentences = sorted(
        top_sentences,
        key=lambda x: x[1]
    )

    summary = " ".join(
        [sentence for _, _, sentence in top_sentences]
    )

    return summary