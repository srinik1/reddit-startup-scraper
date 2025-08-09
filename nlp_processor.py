import spacy
import re
import string

class NLPProcessor:
    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")
        # Keywords that often indicate problems
        self.problem_keywords = [
            "struggling", "problem", "issue", "difficult", "hard",
            "can't", "cannot", "trouble", "frustrated", "help", "stuck"
        ]

    def clean_text(self, text):
        """Lowercase, remove punctuation, extra spaces"""
        text = text.lower()
        text = text.translate(str.maketrans("", "", string.punctuation))
        text = re.sub(r"\s+", " ", text).strip()
        return text

    def extract_problem_sentences(self, text):
        """Return sentences containing problem-related keywords"""
        doc = self.nlp(text)
        sentences = []
        for sent in doc.sents:
            sent_text = sent.text.strip()
            if any(kw in sent_text.lower() for kw in self.problem_keywords):
                sentences.append(sent_text)
        return sentences
