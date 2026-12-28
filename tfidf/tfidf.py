import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

# TF-IDF (Term Frequency–Inverse Document Frequency) é uma métrica numérica usada em PLN e busca para medir o quão importante uma palavra é para um documento dentro de um conjunto de textos (corpus).
# A ideia central é simples: palavras que se repetem muito em um texto específico — mas são raras no resto da coleção — ganham peso maior do que termos genéricos que aparecem em tudo

documents = [
  "O gato dorme no sofá da sala",
  "O cachorro late no quintal de casa",
  "O gato e o cachorro brincam juntos no quintal",
]

# Lista simples de stopwords em português para limpar palavras sem peso semântico
stopwords_pt = ["o", "a", "os", "as", "no", "na", "da", "de", "e"]

# Inicializa e ajusta o vetorizador
vectorizer = TfidfVectorizer(stop_words=stopwords_pt)
matriz_tfidf = vectorizer.fit_transform(documents)

# Converte para DataFrame apenas para visualizar os pesos facilmente
df_tfidf = pd.DataFrame(
  matriz_tfidf.toarray(),
  columns=vectorizer.get_feature_names_out(),
  index=[f"Doc {i+1}" for i in range(len(documents))]
)

print(df_tfidf.round(3))
# brincam  cachorro   casa  dorme   gato  juntos   late  quintal   sala   sofá
# Doc 1    0.000     0.000  0.000  0.529  0.402   0.000  0.000    0.000  0.529  0.529
# Doc 2    0.000     0.428  0.563  0.000  0.000   0.000  0.563    0.428  0.000  0.000
# Doc 3    0.517     0.394  0.000  0.000  0.394   0.517  0.000    0.394  0.000  0.000
