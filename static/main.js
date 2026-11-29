document.addEventListener("DOMContentLoaded", () => {
    const selectParfum = document.getElementById("parfum");
    const inputQuantite = document.getElementById("quantite");
    const affichageTotal = document.getElementById("total-estime");
    const boutonsCommander = document.querySelectorAll(".btn-commander");

    const PRIX_PAR_POT = 250; // Rs 250 par pot de 400g

    // 1. Calculer et afficher le total en direct
    function mettreAJourTotal() {
        const quantite = parseInt(inputQuantite.value) || 1;
        const total = quantite * PRIX_PAR_POT;
        if (affichageTotal) {
            affichageTotal.textContent = `Total estimé : Rs ${total}`;
        }
    }

    if (inputQuantite) {
        inputQuantite.addEventListener("input", mettreAJourTotal);
        mettreAJourTotal();
    }

    // 2. Pré-sélectionner le parfum au clic sur une carte produit
    boutonsCommander.forEach((bouton) => {
        bouton.addEventListener("click", (e) => {
            const carte = e.target.closest(".carte");
            if (!carte) return;

            const titreProduit = carte.querySelector("h3").textContent.trim();

            // Sélectionne l'option correspondante dans le menu déroulant
            for (let option of selectParfum.options) {
                if (titreProduit.includes(option.value) || option.value.includes(titreProduit.replace("La ", ""))) {
                    selectParfum.value = option.value;
                    break;
                }
            }
        });
    });
});
