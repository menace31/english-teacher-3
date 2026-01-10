# Rapport du Projet : English Teacher 3

## 📋 Vue d'ensemble

**English Teacher 3** est un système automatisé d'apprentissage de vocabulaire anglais qui génère des decks Anki à partir de sous-titres de films et séries. Le projet utilise l'intelligence artificielle et le traitement du langage naturel (NLP) pour extraire, filtrer et organiser du vocabulaire anglais de niveau intermédiaire à avancé.

## 🎯 Objectif du projet

L'objectif principal est de faciliter l'apprentissage de l'anglais en créant automatiquement des cartes de révision Anki enrichies à partir de contenus authentiques (films, séries TV). Chaque carte contient :
- Le mot anglais avec prononciation audio
- La traduction française
- Des exemples d'utilisation tirés du dictionnaire
- Une interface interactive pour la mémorisation

## 🏗️ Architecture du projet

### Structure des fichiers

```
english-teacher-3/
├── anki/
│   ├── main.py              # Script principal orchestrant le processus
│   ├── deck_anki.py         # Modèle de carte Anki personnalisé
│   ├── translate.py         # Module de traduction et définitions
│   ├── speech.py            # Génération de fichiers audio (prononciation)
│   ├── utils.py             # Utilitaires (extraction, filtrage, nettoyage)
│   ├── vocabulaire.csv      # Base de données des mots déjà appris (1046 mots)
│   ├── stats.json           # Statistiques d'utilisation du système
│   ├── subtitles/           # Dossier contenant les fichiers de sous-titres
│   │   ├── TronLegacydvdEVO.srt
│   │   ├── Gravity Falls (plusieurs épisodes)
│   │   └── Good.Boy.2025.srt
│   └── Tron Legacy.apkg     # Deck Anki généré
```

## 🔧 Fonctionnalités détaillées

### 1. Extraction du vocabulaire (`utils.py`)

Le module `utils.py` contient les fonctions d'analyse linguistique :

**Fonctions clés :**
- `read_sub_text()` : Lit et parse les fichiers de sous-titres (.srt, .sub)
- `clean_text()` : Nettoie le texte (caractères spéciaux, minuscules)
- `find_vocab()` : Utilise Spacy pour extraire les lemmes des mots
  - Identifie les verbes à particules (phrasal verbs)
  - Extrait noms, verbes, adjectifs, adverbes et auxiliaires
- `extract_vocab()` : Combine toutes les étapes pour extraire le vocabulaire unique

**Filtrage intelligent :**
- `difficulty_level()` : Évalue le niveau CECRL (A2 à C2) basé sur la fréquence d'utilisation (Zipf)
- `is_english_word()` : Vérifie la validité du mot avec le dictionnaire Enchant
- `word_similar()` : Détecte les mots trop similaires (anglais/français) avec Jellyfish

### 2. Traduction et définitions (`translate.py`)

**Traduction :**
- Utilise `deep_translator` avec Google Translate pour la traduction automatique EN→FR

**Définitions et exemples :**
- Interroge l'API Dictionary API (dictionaryapi.dev)
- Extrait jusqu'à 3 exemples d'utilisation réels du mot
- Fournit un contexte d'utilisation authentique

### 3. Génération audio (`speech.py`)

**Prononciation :**
- Utilise Google Text-to-Speech (gTTS) pour générer les fichiers audio
- Gestion des erreurs 429 (rate limiting) avec système de retry exponentiel
- Cache les fichiers MP3 pour éviter les régénérations

### 4. Création de decks Anki (`deck_anki.py`)

**Modèle de carte personnalisé :**
- **Recto** : Lecture audio automatique avec bouton pour afficher le mot
- **Verso** : 
  - Mot anglais
  - Traduction française
  - Définition et exemples
  - Zone de texte pour notes personnelles
  - Champ de saisie pour tester la traduction

**Design :**
- Interface claire et lisible
- Style épuré (police Arial, fond blanc)
- Interaction avec boutons JavaScript

### 5. Orchestration principale (`main.py`)

Le script principal coordonne l'ensemble du processus :

**Workflow :**
1. Lecture du fichier de vocabulaire existant (`vocabulaire.csv`)
2. Extraction des mots depuis les sous-titres
3. Filtrage selon plusieurs critères :
   - Longueur minimale (> 1 caractère)
   - Validité (mot anglais reconnu)
   - Niveau de difficulté (B2, C1 uniquement)
   - Exclusion des mots déjà appris
   - Exclusion des mots trop similaires EN/FR
4. Pour chaque mot valide :
   - Traduction automatique
   - Recherche de définition et exemples
   - Génération de fichier audio
   - Ajout au deck Anki
5. Sauvegarde du package Anki (.apkg)
6. Mise à jour du vocabulaire et des statistiques

## 📊 Statistiques d'utilisation

Basées sur le dernier traitement (fichier `stats.json`) :

| Catégorie | Nombre | Pourcentage |
|-----------|--------|-------------|
| **Mots totaux traités** | 1023 | 100% |
| ✅ **Mots ajoutés avec succès** | 123 | 12.02% |
| ❌ Trop courts (≤ 1 car.) | 4 | 0.39% |
| ❌ Pas anglais | 95 | 9.29% |
| ❌ Trop faciles (A2/B1) | 615 | 60.12% |
| ❌ Trop difficiles (C2) | 11 | 1.07% |
| ❌ Déjà appris | 59 | 5.77% |
| ❌ Trop similaires | 116 | 11.34% |

**Analyse :**
- Le système filtre environ **88%** des mots extraits
- Seuls **12%** des mots sont jugés pertinents pour l'apprentissage
- La majorité des rejets (60%) sont des mots trop faciles (niveau A2/B1)
- **1046 mots** ont déjà été appris et sont stockés dans la base de données

## 🛠️ Technologies utilisées

### Bibliothèques Python

| Bibliothèque | Usage |
|--------------|-------|
| **genanki** | Création de decks Anki (.apkg) |
| **spacy** | Traitement du langage naturel (NLP), lemmatisation |
| **pandas** | Gestion des données (vocabulaire CSV) |
| **deep_translator** | Traduction EN→FR via Google Translate |
| **gTTS** | Text-to-speech pour la prononciation |
| **enchant** | Vérification orthographique anglaise |
| **wordfreq** | Calcul de fréquence des mots (niveau de difficulté) |
| **jellyfish** | Calcul de similarité phonétique (soundex) |
| **requests** | Requêtes HTTP pour l'API Dictionary |

### APIs externes

- **Dictionary API** (dictionaryapi.dev) : Définitions et exemples
- **Google Translate** : Traduction automatique
- **Google Text-to-Speech** : Génération audio

## 💡 Points forts du projet

1. **Automatisation complète** : De l'extraction à la génération du deck Anki
2. **Filtrage intelligent** : Exclut les mots non pertinents (trop faciles, déjà connus, etc.)
3. **Contenu riche** : Audio + traduction + définition + exemples
4. **Évite les doublons** : Système de suivi des mots déjà appris
5. **Statistiques détaillées** : Suivi de l'efficacité du filtrage
6. **Support multi-formats** : .srt et .sub pour les sous-titres
7. **Gestion d'erreurs** : Retry automatique pour l'API TTS

## 🎓 Cas d'usage

**Exemple concret : Film "Tron Legacy"**

Le système a traité le film "Tron Legacy" :
- Extraction des sous-titres complets
- Identification de 1023 mots uniques
- Filtrage selon les critères
- Création d'un deck de 123 nouvelles cartes
- Package `Tron Legacy.apkg` prêt à importer dans Anki

**Autres contenus traités :**
- Série "Gravity Falls" (plusieurs épisodes)
- Film "Good Boy" (2025)

## 🔄 Workflow d'utilisation

```
1. Placer les fichiers .srt dans /subtitles/
           ↓
2. Configurer le nom du film/série dans main.py
           ↓
3. Exécuter main.py
           ↓
4. Le système extrait et filtre le vocabulaire
           ↓
5. Pour chaque mot validé :
   - Traduction FR
   - Recherche de définition
   - Génération audio MP3
           ↓
6. Création du package Anki (.apkg)
           ↓
7. Mise à jour de vocabulaire.csv et stats.json
           ↓
8. Importation dans Anki pour révision
```

## 🎯 Niveaux ciblés

Le système se concentre sur les niveaux **B2** et **C1** du CECRL :

- **B2** : Niveau intermédiaire supérieur (utilisateur indépendant)
- **C1** : Niveau avancé (utilisateur expérimenté)

Les niveaux **A2/B1** (trop faciles) et **C2** (trop avancés) sont exclus.

**Échelle Zipf utilisée :**
- Zipf ≥ 5.5 → A2 (exclu)
- Zipf ≥ 4.5 → B1 (exclu)
- Zipf ≥ 3.5 → **B2** (accepté)
- Zipf ≥ 2.5 → **C1** (accepté)
- Zipf < 2.5 → C2 (exclu)

## 🔒 Qualité et validation

**Critères de validation d'un mot :**
1. ✅ Longueur > 1 caractère
2. ✅ Reconnu comme mot anglais valide
3. ✅ Niveau B2 ou C1
4. ✅ Non présent dans vocabulaire.csv
5. ✅ Non similaire phonétiquement à sa traduction française
6. ✅ Traduction française trouvée
7. ✅ Fichier audio généré avec succès

## 📈 Résultats

**Base de données actuelle :**
- **1046 mots** dans vocabulaire.csv
- Chaque mot est associé à son niveau CECRL
- Historique complet pour éviter les doublons

**Efficacité :**
- Taux d'acceptation : ~12% des mots extraits
- Garantit un vocabulaire de qualité et adapté au niveau

## 🚀 Évolutions possibles

1. **Interface utilisateur** : Application web pour faciliter l'utilisation
2. **Personnalisation** : Choix des niveaux CECRL par l'utilisateur
3. **Support multilingue** : Autres langues cibles que le français
4. **Contexte enrichi** : Ajouter la phrase complète du sous-titre
5. **Révision espacée** : Intégration directe avec l'algorithme Anki
6. **Images** : Ajouter des images pour le vocabulaire concret
7. **Batch processing** : Traiter plusieurs films/épisodes en une fois

## 📝 Conclusion

**English Teacher 3** est un outil sophistiqué qui combine NLP, APIs externes et génération automatique de contenu pour créer une expérience d'apprentissage optimisée. Le système filtre intelligemment le vocabulaire pour ne conserver que les mots pertinents au niveau de l'apprenant, tout en enrichissant chaque carte avec audio, traductions et exemples authentiques.

Le projet démontre une excellente utilisation des technologies modernes de traitement du langage naturel et d'automatisation pour l'apprentissage des langues. Avec plus de 1000 mots déjà catalogués et un taux de réussite de 12%, le système prouve son efficacité dans la sélection de vocabulaire de qualité.

---

*Rapport généré le 10 janvier 2026*
*Projet : English Teacher 3*
*Auteur : menace31*
