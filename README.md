# Graph-Based Text Summarization using TextRank

An end-to-end Extractive Text Summarization web application built using Natural Language Processing (NLP) and the TextRank algorithm. The system preprocesses textual data, converts sentences into TF-IDF vectors, and computes semantic similarity using Cosine Similarity. A weighted sentence graph is constructed where sentences act as nodes and similarity scores form edges. The PageRank algorithm is then applied to rank the most important sentences and generate concise summaries. The project is developed using NLTK, Scikit-learn, NetworkX, and Streamlit.

---

#  Features

* TextRank based extractive summarization
* TF-IDF vectorization
* Cosine similarity based sentence ranking
* PageRank graph algorithm
* NLP preprocessing using NLTK
* Adjustable summary length
* Streamlit based interactive UI

---

#  Tech Stack

* Python
* NLTK
* Scikit-learn
* NetworkX
* NumPy
* Streamlit

---

# 📂 Project Structure

```text
├── app.py
├── summarizer.py
├── utils.py
├── requirements.txt
├── runtime.txt
└── README.md
```

---

#  Workflow

The summarization pipeline follows:

```text
Input Text
   ↓
Sentence Tokenization
   ↓
Text Preprocessing
   ↓
TF-IDF Vectorization
   ↓
Cosine Similarity Matrix
   ↓
Graph Construction
   ↓
PageRank Algorithm
   ↓
Top Ranked Sentences
   ↓
Generated Summary
```

---

# NLP Preprocessing

Text preprocessing includes:

* Lowercasing
* Contraction expansion
* Special character removal
* Tokenization
* Stopword removal
* Porter stemming

---

# TextRank Implementation

```python
# TF-IDF vectors
vectors = vectorizer.fit_transform(clean_sentences)

# Cosine similarity matrix
similarity_matrix = cosine_similarity(vectors)

# Graph creation
graph = nx.from_numpy_array(similarity_matrix)

# PageRank scoring
scores = nx.pagerank(graph)
```

---

# Running the Project

Clone the repository:

```bash
git clone https://github.com/YASHARTH1630/graph-based-text-summarization
```

Move into project directory:

```bash
cd graph-based-text-summarization
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run Streamlit app:

```bash
streamlit run app.py
```

---

# Requirements

```txt
streamlit
nltk
numpy
networkx
scikit-learn
```

---

# Deployment

The application can be deployed using:

* Streamlit Community Cloud
  
## 🌐 Live Demo
https://graph-based-text-summarization-i9c3c6at2s3r2yaelsjaj3.streamlit.app/


Required deployment files:

* `app.py`
* `requirements.txt`
* `runtime.txt`
* `summarizer.py`
* `utils.py`

---

#  Future Improvements

* Transformer based summarization
* BERT sentence embeddings
* PDF/DOCX summarization
* Downloadable summaries
* Multi-language support

---


# 👨‍💻 Author
YASHARTH YASH

**Yasharth**
