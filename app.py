from flask import Flask, render_template, request, redirect
import urllib.parse

app = Flask(__name__)

# Vos tarifs en Roupies (Rs) sécurisés côté serveur
PRIX_POTS = {
    "Classique Lakaz": 250,
    "Mazavaroo / Piment": 275,
    "Ail & Limon": 200,
    "Cateless": 100,
    "Poulet Croustillant": 300,
    "Gyoza": 250,
}

NUMERO_WHATSAPP = "23057344195"  # Remplacez par votre vrai numéro à Maurice

@app.route("/")
def accueil():
    return render_template("index.html")
@app.route("/histoire")
def histoire():
    return render_template("histoire.html")
@app.route("/gajak")
def gajak():
    return render_template("gajak.html")

@app.route("/commander", methods=["POST"])
def commander():
    # 1. Récupérer les données du formulaire HTML
    nom = request.form.get("nom")
    parfum = request.form.get("parfum")
    quantite = int(request.form.get("quantite", 1))
    ville = request.form.get("ville")

    # 2. Calculer le total
    prix_unitaire = PRIX_POTS.get(parfum, 250)
    total = prix_unitaire * quantite

    # 3. Construire le message WhatsApp proprement
    message = (
        f"Bonjour Wendy ! Je souhaite passer commande :\n"
        f"- Client : {nom}\n"
        f"- Produit : {quantite}x Pot {parfum}\n"
        f"- Livraison : {ville}\n"
        f"- Total estimé : Rs {total}"
    )

    # 4. Encoder le texte pour l'URL (gère les espaces, accents et retours à la ligne)
    message_encode = urllib.parse.quote(message)
    lien_whatsapp = f"https://wa.me/{NUMERO_WHATSAPP}?text={message_encode}"

    # 5. Rediriger le client directement vers WhatsApp
    return redirect(lien_whatsapp)

if __name__ == "__main__":
    app.run(debug=True)


