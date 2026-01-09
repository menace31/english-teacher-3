import pandas as pd
import genanki
import json
import os
from deck_anki import my_model
from translate import translator, definition
from speech import pronounce
from utils import *

def create_vocabs_from_movie(path: str, movie_name: str):
    """
    Ajoute tous les mots de vocabulaire à partir des sous titres d'un film.
    """
    subtitles_path = path
    movie_name = movie_name
    words = extract_vocab(subtitles_path)
    bulk_add("data/vocab.", words, movie_name=movie_name)

def bulk_add(db_path: str, words, movie_name: str):
    count = 0
    number_words = [0]
    stats = {
        "total_words": len(words),
        "too_small": 0,
        "not_english": 0,
        "too_easy": 0,
        "too_high": 0,
        "already_learned": 0,
        "too_similar": 0,
        "succes": 0,
    }

    for word in words:
        print(f"{count}:")
        level = difficulty_level(word)
        if len(word) <= 1:
            print("❌")
            print(f"Mot anglais : {word} -> word too small")
            stats["too_small"] += 1
        elif is_english_word(word.split()[0]) == False:
            print("❌")
            print(f"Mot anglais : {word} -> is not an english word")
            stats["not_english"] += 1
        elif level == "A2" or level == "B1":
            print("❌")
            print(f"Mot anglais : {word} -> level too easy")
            stats["too_easy"] += 1
        elif level == "C2":
            print("❌")
            print(f"Mot anglais : {word} -> level too high")
            stats["too_high"] += 1
        elif word in test_vocab:
            print("❌")
            print(f"Mot anglais : {word} -> word is already learned")
            stats["already_learned"] += 1
        else:
            fr_name = translator(word)
            if word_similar(fr_name, word):
                print("❌")
                print(f"{word} and {fr_name} are too similar")
                stats["too_similar"] += 1
            else:
                print("✅")
                add_vocab(word, fr_name, level, movie_name, number_words)
                stats["succes"] += 1
        count += 1
        print(f"progress: {round(count / len(words) * 100)}% and {number_words[0]} words\n")
    stats_file = "stats.json"
    if os.path.exists(stats_file):
        with open(stats_file, "r") as f:
            existing_stats = json.load(f)
        for key in stats:
            existing_stats[key] = existing_stats.get(key, 0) + stats[key]
        stats = existing_stats

    with open(stats_file, "w") as f:
        json.dump(stats, f, indent=4)

    print("\n--- Statistiques ---")
    for key, value in stats.items():
        if key != "total_words" and stats["total_words"] > 0:
            percentage = (value / stats["total_words"]) * 100
            print(f"{key}: {value} ({round(percentage, 2)}%)")
        else:
            print(f"{key}: {value}")

    return stats


def add_vocab(en_name: str, fr_name: str, level: str, movie_name: str, number_words):
    defini = definition(en_name)
    if not defini:
        defini = "Aucune définition trouvée."
    audio_path = pronounce(en_name)
    if os.path.exists(audio_path) and fr_name:
        dict_vocab[en_name] = {"fr_name":fr_name, "definition":defini, "audio": audio_path}
        old_vocab.loc[len(old_vocab)] = [en_name,level]
        number_words[0] += 1
    else:
        print(f"Erreur lors de l'ajout de {en_name} ({fr_name}) au dictionnaire. Vérifiez la prononciation ou la traduction.")
dict_vocab = {}

for filename in os.listdir():
    if filename.endswith(".mp3"):
        os.remove(filename)

old_vocab = pd.read_csv('vocabulaire.csv', encoding='utf-8-sig')
test_vocab = old_vocab['en_name'].tolist()
movie_name = "Tron Legacy"
create_vocabs_from_movie("subtitles/TronLegacydvdEVO.srt", movie_name)

my_deck = genanki.Deck(
    2059400110,
    movie_name
)

for word_en, data in dict_vocab.items():
    mot_fr = data["fr_name"]
    definition = data["definition"]
    audio = f"[sound:{data['audio']}]"

    note = genanki.Note(
        model=my_model,
        fields=[word_en, mot_fr, definition, audio]
    )
    my_deck.add_note(note)

package = genanki.Package(my_deck)

# Ajouter les fichiers audio au package
package.media_files = [f"{data['audio']}" for data in dict_vocab.values()]
print(package.media_files)
package.write_to_file(f"{movie_name}.apkg")
print(f"Fichier créé : {movie_name}.apkg")

for filename in os.listdir():
    if filename.endswith(".mp3"):
        os.remove(filename)

old_vocab.to_csv('vocabulaire.csv', index=False, encoding='utf-8-sig')