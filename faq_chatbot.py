import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
nltk.download('stopwords', quiet=True)
from nltk.corpus import stopwords

stop_words = set(stopwords.words('english'))

def preprocess(text):
    tokens = text.lower().split()
    tokens = [t.strip(string.punctuation) for t in tokens]
    tokens = [t for t in tokens if t and t not in stop_words]
    return ' '.join(tokens)

faqs = [
    {"question": "How do I track my order?",
     "answer": "Visit 'My Orders' in your account to see real-time tracking updates."},
    {"question": "What is your return policy?",
     "answer": "We offer a 30-day hassle-free return. Items must be unused in original packaging."},
    {"question": "How long does shipping take?",
     "answer": "Standard shipping takes 5-7 business days. Free on orders over $50."},
    {"question": "How do I cancel my order?",
     "answer": "Cancel within 2 hours of placing. After shipping, use our return process."},
    {"question": "What payment methods do you accept?",
     "answer": "We accept Visa, Mastercard, PayPal, Apple Pay, and Google Pay."},
    {"question": "How do I contact customer support?",
     "answer": "Email support@store.com or call 1-800-SHOP-NOW. Available 24/7."},
]

faq_questions   = [f["question"] for f in faqs]
preprocessed_qs = [preprocess(q) for q in faq_questions]

vectorizer   = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(preprocessed_qs)

def get_best_answer(user_query):
    processed  = preprocess(user_query)
    query_vec  = vectorizer.transform([processed])
    scores     = cosine_similarity(query_vec, tfidf_matrix)[0]
    best_idx   = scores.argmax()
    best_score = scores[best_idx]

    print(f"\n[NLP] Tokens  : {processed.split()}")
    print(f"[NLP] Score   : {best_score:.2f}")
    print(f"[NLP] Matched : {faq_questions[best_idx]}")

    if best_score < 0.1:
        return "Sorry, I couldn't find a match. Try rephrasing."
    return faqs[best_idx]["answer"]

print("=" * 50)
print("  FAQ Chatbot  |  type 'quit' to exit")
print("=" * 50)

while True:
    user_input = input("\nYou: ").strip()
    if not user_input:
        continue
    if user_input.lower() in ('quit', 'exit', 'bye'):
        print("Bot: Goodbye!")
        break
    print(f"Bot: {get_best_answer(user_input)}")