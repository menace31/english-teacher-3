from deep_translator import GoogleTranslator
import requests

def translator(mot):
    # Traduction automatique
    traduction = GoogleTranslator(source='en', target='fr').translate(mot)
    print(f"Mot anglais : {mot}")
    print(f"Traduction française : {traduction}")
    return traduction

def definition(mot):
    # Recherche de la définition du mot
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{mot}"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        count = 0
        example = ""
        if isinstance(data, list) and len(data) > 0:
            for i in data[0]['meanings']:
                for j in i['definitions']:
                    if 'example' in j:
                        example += (f"- {j['example']}\n")
                        count += 1
                    if count >= 3:
                        return example
            return example
        else:
            return "Aucun exemple trouvée."
    else:
        return "Erreur lors de la récupération de l'exemple."