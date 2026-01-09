import genanki

# 1. Modèle personnalisé avec audio + hint + champ de saisie
my_model = genanki.Model(
    1607392319,
    'Modèle Audio avec Hint',
    fields=[
        {'name': 'MotAnglais'},
        {'name': 'TraductionFr'},
        {'name': 'Definition'},
        {'name': 'Audio'},
    ],
    templates=[
        {
            'name': 'Carte recto-verso',
            'qfmt': """
<strong>Traduisez en français :</strong><br>
{{Audio}}<br><br>

<button onclick="document.getElementById('hint').style.display='block'">Afficher le mot</button><br>
<div id="hint" style="display:none; color:gray;"><em>{{MotAnglais}}</em></div>

<hr id="answer">
{{type:TraductionFr}}
""",
            'afmt': """
{{FrontSide}}

<hr>
<strong>Mot anglais :</strong> {{MotAnglais}}<br>
<strong>Traduction :</strong> {{TraductionFr}}<br>
<strong>Définition :</strong> {{Definition}}

<br><br>
<textarea rows="4" cols="50" placeholder="Écrivez ici votre propre phrase ou remarque..."></textarea>

""",
        },
    ],
    css="""
.card {
  font-family: arial;
  font-size: 20px;
  text-align: left;
  color: black;
  background-color: white;
}
audio {
  margin-bottom: 10px;
}
"""
)