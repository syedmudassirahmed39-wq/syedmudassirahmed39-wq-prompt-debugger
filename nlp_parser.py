import spacy

nlp = spacy.load("en_core_web_sm")

def extract_subject_nlp(text):
    doc = nlp(text)
    nouns = [t.text for t in doc if t.pos_ in ("NOUN", "PROPN")]
    return " ".join(nouns) if nouns else "the subject"
