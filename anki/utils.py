import os
import re
import spacy
import enchant
from wordfreq import zipf_frequency
import jellyfish

nlp = spacy.load("en_core_web_sm")
en_dict = enchant.Dict("en_US")

def clean_text(text: str) -> str:
    """
    Nettoie le texte en supprimant les caractères spéciaux et en le mettant en minuscules.
    """
    return re.sub(r"[^\wÀ-ÿ\s]", "", text.lower())

def find_vocab(text: str):
    """
    Retourne la liste des mots de vocabulaire trouvés dans `text` sous leur forme lemma.
    Prend en compte les verbes à particules grâce à Spacy.
    """
    doc = nlp(clean_text(text))
    phrasals,skip = [],False
    for token in doc:
        if skip:
            skip = False
            continue
        if token.pos_ == "VERB":
            for child in token.children:
                if child.dep_ == "prt":
                    phrasals.append(f"{token.lemma_} {child.lemma_}")
                    skip = True
            if not skip:
                phrasals.append(token.lemma_)
                continue
        elif token.pos_ in {"NOUN", "VERB", "ADJ", "ADV","AUX"}:
            phrasals.append(token.lemma_)
    return phrasals

def difficulty_level(word):
    z = zipf_frequency(word, "en")
    if z >= 5.5: return "A2"
    if z >= 4.5: return "B1"
    if z >= 3.5: return "B2"
    if z >= 2.5: return "C1"
    return "C2"

def is_english_word(w):
    return en_dict.check(w)

def word_similar(w1,w2):
    return jellyfish.soundex(w1) == jellyfish.soundex(w2)

def extract_vocab(sub_path: str) -> set:
    """
    Extrait le vocabulaire d'un fichier.
    - sub_path : chemin vers le fichier de sous-titres (.srt, .vtt, etc.)
    Retourne un ensemble du vocabulaire trouvés.
    """
    all_text = read_sub_text(sub_path)
    return set(find_vocab(all_text))

def read_sub_text(path: str) -> str:
    """
    Lit un fichier de sous-titres et renvoie tout le texte combiné
    (sans les timecodes ni les numéros de ligne) dans une seule chaîne.
    Supporte :
      - MicroDVD .sub : {start}{end}Texte
      - SubRip   .srt : index, timecodes "HH:MM:SS,mmm --> HH:MM:SS,mmm", texte
    """

    ext = os.path.splitext(path)[1].lower()
    texts = []
    
    if ext == ".sub":
        pattern = re.compile(r"\{\d+\}\{\d+\}(.*)")
        with open(path, encoding="latin-1") as f:
            for line in f:
                m = pattern.match(line.strip())
                if m:
                    texts.append(m.group(1))
    
    elif ext == ".srt":
        timecode_re = re.compile(r"\d{2}:\d{2}:\d{2},\d{3}\s-->\s\d{2}:\d{2}:\d{2},\d{3}")
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                line_stripped = line.strip()
                if (not line_stripped or line_stripped.isdigit() or timecode_re.match(line_stripped)): 
                    continue
                texts.append(line_stripped)
    else:
        raise ValueError(f"Format non supporté : {ext}")

    return "\n".join(texts)