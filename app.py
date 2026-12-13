# Importation des modules nécessaires (slides 98, 113, 132)
from flask import Flask, render_template, request
import json
# Création de l'application Flask (slide 99)
app = Flask(__name__)
# Liste de dictionnaires contenant les personnes (slides 31 et 32)
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15}
]
# Affichage de la page principale (slides 105 et 113)
@app.route("/")
def index():
    lignes = len(persons)
    points = 0
    for personne in persons:
        points += personne["points"]
    return render_template("index.html", persons=persons, lignes=lignes, points=points)
# Affichage du formulaire d'ajout (slides 105 et 113)
@app.route("/formAdd")
def formAdd():
    return render_template("formAdd.html")
# Ajout d'une personne avec le formulaire POST (slides 131 et 132)
@app.route("/addPerson", methods=["POST"])
def addPerson():
    nom = request.form["nom"]
    prenom = request.form["prenom"]
    persons.append({"nom": nom, "prenom": prenom, "points": int(request.form["points"])})
    lignes = len(persons)
    points = 0
    for personne in persons:
        points += personne["points"]
    return render_template("index.html", persons=persons, lignes=lignes, points=points)
# Affichage du formulaire de suppression (slides 105 et 113)
@app.route("/formDelete")
def formDelete():
    return render_template("formDelete.html")
# Suppression d'une personne avec le formulaire POST (slides 131 et 132)
@app.route("/deletePerson", methods=["POST"])
def deletePerson():
    identifiant = int(request.form["id"])
    persons.pop(identifiant - 1)
    lignes = len(persons)
    points = 0
    for personne in persons:
        points += personne["points"]
    return render_template("index.html", persons=persons, lignes=lignes, points=points)
# Affichage des données au format JSON (slide 33)
@app.route("/dataJson")
def dataJson():
    lignes = len(persons)
    points = 0
    for personne in persons:
        points += personne["points"]
    donnees = {"persons": persons, "lignes": lignes, "points": points}
    donnees_json = json.dumps(donnees)
    return render_template("dataJson.html", donnees=donnees_json)
# Lancement du serveur Flask (slide 137)
if __name__ == "__main__":
    app.run(debug=True, port=5000)
