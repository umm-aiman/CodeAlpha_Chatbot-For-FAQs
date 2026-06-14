# 🤖 FAQ Chatbot with NLP & Cosine Similarity

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![NLTK](https://img.shields.io/badge/NLP-NLTK-green?style=flat-square)
![scikit-learn](https://img.shields.io/badge/ML-scikit--learn-orange?style=flat-square)
![Status](https://img.shields.io/badge/Status-Working-brightgreen?style=flat-square)

> A smart terminal-based FAQ Chatbot that understands your questions using
> real Natural Language Processing — not just keyword matching.

---

## 📌 What This Project Does

Ever typed a question into a chatbot and got a completely wrong answer?
This project fixes that. Instead of looking for exact word matches, it uses
**TF-IDF vectorization** and **cosine similarity** to find the *most
semantically similar* FAQ — even if you phrase the question differently.

Ask *"how long does delivery take?"* and it correctly matches
*"How long does shipping take?"* — because it understands meaning, not just words.

---

## 🧠 NLP Pipeline (Step by Step)
User Input

│

▼

┌─────────────────────────────┐

│  Step 1 — Tokenization      │  Split sentence into individual words

│  "How long does shipping"   │  → ['How', 'long', 'does', 'shipping']

└─────────────────────────────┘

│

▼

┌─────────────────────────────┐

│  Step 2 — Stopword Removal  │  Remove common words (the, is, do, how...)

│  ['long', 'shipping']       │  → only meaningful words remain

└─────────────────────────────┘

│

▼

┌─────────────────────────────┐

│  Step 3 — TF-IDF Vectors    │  Convert words to numerical vectors

│  Word importance scoring    │  → rare words get higher weight

└─────────────────────────────┘

│

▼

┌─────────────────────────────┐

│  Step 4 — Cosine Similarity │  Compare query vector vs all FAQ vectors

│  Score between 0.0 – 1.0   │  → 1.0 = perfect match, 0.0 = no match

└─────────────────────────────┘

│

▼

┌─────────────────────────────┐

│  Step 5 — Best Match        │  Return the FAQ with the highest score

│  Display answer to user     │  → Chatbot responds!

└─────────────────────────────┘

---

## 📁 Project Structure
FAQ-Chatbot/

│

├── faq_chatbot.py       # Main chatbot script

├── README.md            # You are here

└── requirements.txt     # Python dependencies

---

## 🛠️ Libraries Used

| Library | Purpose |
|---|---|
| `nltk` | Stopword removal using English corpus |
| `scikit-learn` | TF-IDF vectorization + cosine similarity |
| `string` | Punctuation removal during preprocessing |

---

## ⚙️ Installation & Setup

### 1. Make sure Python is installed
```bash
python --version
# Should show Python 3.8 or higher
```

### 2. Install required libraries
```bash
pip install nltk scikit-learn
```

### 3. Run the chatbot
```bash
python faq_chatbot.py
```

---

## 💬 How to Use

Once you run the script, you will see:

<img width="463" height="152" alt="image" src="https://github.com/user-attachments/assets/4cb1893f-d902-47f7-b88d-42df6852c91a" />
<img width="521" height="121" alt="image" src="https://github.com/user-attachments/assets/48e5cdac-c00e-443e-b618-ae265ceffc95" />
## 🚀 Possible Improvements

- [ ] Add a graphical UI using Tkinter or Flask
- [ ] Expand FAQ database with more topics
- [ ] Use SpaCy for lemmatization (better word normalization)
- [ ] Add intent classification using machine learning
- [ ] Deploy as a web chatbot using Streamlit


---

## 📄 License

This project is for educational purposes.
Feel free to use, modify, and learn from it.

---

*Built with curiosity, Python, and a lot of terminal testing* 🖥️


