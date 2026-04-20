# 🧠 Processamento de Linguagem Natural (NLP) - CS224N Stanford

[![Português](https://img.shields.io/badge/Lang-Portugu%C3%AAs-green)](#português)
[![English](https://img.shields.io/badge/Lang-English-blue)](#english)

---

<h2 id="português">📖 Sobre o Projeto</h2>

Este projeto consiste em um caderno estruturado de estudos práticos e teóricos baseado na renomada disciplina **CS224N: Natural Language Processing with Deep Learning** da Universidade de Stanford. O objetivo principal aqui é não apenas consumir o conteúdo das aulas, mas documentar e implementar, através de código limpo e explicações profundas, as raízes e as evoluções lógicas do Processamento de Linguagem Natural.

### 🚀 Tecnologias e Bibliotecas Utilizadas

- **Python** (Linguagem fundamental e orientadora dos dados)
- **PyTorch** (Construção de tensores, cálculo de _loss_ e modelagem customizada de redes de Embeddings)
- **Scikit-Learn** (Módulos de extração de features TF-IDF e modelagem clássica com Regressões Lineares/Probabilísticas)
- **NLTK (Natural Language Toolkit)** (Lematização estrutural de alto nível com WordNet e _Stemming_ por regras brutas como RSLP)
- **Hugging Face / Transformers** (Demonstração de encapsulamento e inferência de ponta utilizando pipelines otimizadas de _Knowledge Distillation_ (DistilBERT))

---

## 📂 Estrutura das Aulas

Abaixo está o conteúdo estudado e implementado em cada aula, organizado pelos principais tópicos abordados nos notebooks:

### 📓 Aula 01

- **1. Introdução Teórica ao Processamento de Linguagem Natural**
  - **O Enigma da Linguagem Humana:** Compreensão da complexidade e flexibilidade das linguagens naturais (fonética, morfologia, sintaxe, semântica e pragmática).
  - **O Cerne do Problema (A Ambiguidade e a Discreta Natureza do Texto):** Demonstração prática em código de como a ambiguidade lexical e sintática confunde computadores quando não há representação de contexto.
  - **Visão Geral do Word2Vec:** Estudo da arquitetura, janelas de contexto e previsões $P(w_{t+j} | w_t)$.
  - **Word2Vec (Função Objetivo):** Matemática por trás da minimização da função objetivo $J(\theta)$ através da log-verossimilhança negativa.
  - **Word2Vec (Função de Predição):** Dissecação da similaridade de vetores $u_o^T v_c$ e a aplicação maciça da função de normalização exponencial Softmax.

### 📓 Aula 02

- **3. Otimização: Descida do Gradiente**
  - **O Problema de Otimização:** O imenso custo de derivar $\theta$ em toda a base de corpus simulada na Função Custo.
  - **Descida do Gradiente:** Algorítmo de ajuste reverso em direção contrária ao gradiente.
  - **Descida do Gradiente Estocástica (SGD):** Solução baseada em amostragens aleatórias limitadas para treinar dezenas de vezes mais rápido em cenários práticos.
- **4. Revisão: A Ideia Central do Word2Vec**
  - **Parâmetros e Computações do Word2Vec:** Resumo das iterações dos tensores e distinção dos papéis das matrizes $U$ (Contexto) e $V$ (Central).
- **5. Exemplo Prático: Visualizando Word Vectors com Gensim**
  - **Carregando Vetores Pré-Treinados (GloVe):** Acesso às grandes extrações treinadas pela Wikipédia com matrizes de 100 dimensões.
  - **Inspeção de Vetores e Similaridade do Cosseno:** Manipulação e comprovação estatística da similaridade de sentido usando código NumPy.
  - **Analogias Vetoriais:** Prova empírica de correlações geométricas como $\vec{king} - \vec{man} + \vec{woman} \approx \vec{queen}$.
  - **Visualização com PCA:** Redução de dimensionalidade 100d -> 2d para enxergar visualmente a formação dos clusters de classe/assunto dos Embeddings mapeados pela rede neural.

---

<h2 id="english">📖 About the Project (English)</h2>

This project consists of a structured notebook for practical and theoretical studies based on the renowned **CS224N: Natural Language Processing with Deep Learning** course at Stanford University. The main objective here is not only to consume the class content but to document and implement, through clean code and deep explanations, the roots and logical evolutions of Natural Language Processing.

### 🚀 Technologies and Libraries Used

- **Python** (Fundamental data-driven programming language)
- **PyTorch** (Tensor construction, loss calculation, and custom Embedding network modeling)
- **Scikit-Learn** (TF-IDF feature extraction modules and classical modeling using Linear/Probabilistic Regressions)
- **NLTK (Natural Language Toolkit)** (High-level structural lemmatization with WordNet and rule-based Stemming like RSLP)
- **Hugging Face / Transformers** (Demonstration of high-end inference encapsulation using optimized pipelines and Knowledge Distillation via DistilBERT)

---

## 📂 Course Structure

Below is the content studied and implemented in each class, organized by the main topics covered in the notebooks:

### 📓 Class 01

- **1. Theoretical Introduction to Natural Language Processing**
  - **The Enigma of Human Language:** Understanding the complexity and flexibility of natural languages across different levels of meaning (phonetics, morphology, syntax, semantics, and pragmatics).
  - **The Core Problem (Ambiguity and the Discrete Nature of Text):** Practical code demonstration of how lexical and syntactic ambiguity confuses computers when lacking context representation.
  - **Word2Vec Overview:** Study of the architecture, context windows, and modeling predictions $P(w_{t+j} | w_t)$.
  - **Word2Vec (Objective Function):** The mathematical reasoning behind minimizing the objective function $J(\theta)$ through negative log-likelihood modeling.
  - **Word2Vec (Prediction Function):** Dissection of the $u_o^T v_c$ vector similarity and the massive application of the Softmax exponential normalization function.

### 📓 Class 02

- **3. Optimization: Gradient Descent**
  - **The Optimization Problem:** Identifying the immense cost of deriving $\theta$ over the entire corpus base loaded in the Cost Function.
  - **Gradient Descent:** Reverse mathematical adjustment algorithm applied in the opposite direction against the evaluated gradient.
  - **Stochastic Gradient Descent (SGD):** Solution based on limited random window sampling designed to train neural networks dozens of times faster effectively.
- **4. Review: The Core Idea of Word2Vec**
  - **Word2Vec Parameters and Computations:** Summary of tensor iterations and the distinction of roles representing matrices $U$ (Context) and $V$ (Center).
- **5. Practical Example: Visualizing Word Vectors with Gensim**
  - **Loading Pre-trained Word Vectors (GloVe):** Applying large-scale Wikipedia-trained models providing real 100-dimensional embeddings.
  - **Accessing Vectors and Cosine Similarity:** Code manipulation using NumPy assessing statistical proof of contextual similarity calculations.
  - **Vector Analogies:** Mathematical empirical demonstration correlating vectors like $\vec{king} - \vec{man} + \vec{woman} \approx \vec{queen}$.
  - **PCA Visualization:** 100d to 2d dimensionality reduction to visually observe the clusters formed regarding related properties evaluated by the neural network training space.

---

## 📬 Contato / Contact

[![LinkedIn](https://img.shields.io/badge/LinkedIn-jr4faelss-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/jr4faelss)
[![Email](https://img.shields.io/badge/Email-jrafaelss35%40gmail.com-D14836?logo=gmail&logoColor=white)](mailto:jrafaelss35@gmail.com)
