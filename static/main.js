document.addEventListener("DOMContentLoaded", () => {
    const selectParfum = document.getElementById("parfum");
    const inputQuantite = document.getElementById("quantite");
    const affichageTotal = document.getElementById("total-estime");
    const boutonsCommander = document.querySelectorAll(".btn-commander");

    const PRIX_PAR_POT = 250; 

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

    boutonsCommander.forEach((bouton) => {
        bouton.addEventListener("click", (e) => {
            const carte = e.target.closest(".carte");
            if (!carte) return;

            const titreProduit = carte.querySelector("h3").textContent.trim();

            for (let option of selectParfum.options) {
                if (titreProduit.includes(option.value) || option.value.includes(titreProduit.replace("La ", ""))) {
                    selectParfum.value = option.value;
                    break;
                }
            }
        });
    });
});
document.addEventListener('DOMContentLoaded', () => {
    let cart = JSON.parse(localStorage.getItem('wendys_cart')) || [];

    const cartContainer = document.getElementById('cart-items-container');
    const cartTotalEl = document.getElementById('cart-total');
    const floatingCart = document.getElementById('floating-cart');
    const floatingCount = document.getElementById('floating-count');
    const floatingTotal = document.getElementById('floating-total');
    const orderDetailsInput = document.getElementById('order-details-input');
    const orderTotalInput = document.getElementById('order-total-input');
    const orderForm = document.getElementById('whatsapp-order-form');

    function updateCartUI() {
        localStorage.setItem('wendys_cart', JSON.stringify(cart));
        cartContainer.innerHTML = '';

        let total = 0;
        let totalItems = 0;
        let summaryText = [];

        if (cart.length === 0) {
            cartContainer.innerHTML = '<p style="color: #777; text-align: center;">Votre panier est vide. Ajoutez un pot ci-dessus !</p>';
            floatingCart.style.display = 'none';
        } else {
            floatingCart.style.display = 'block';

            cart.forEach((item, index) => {
                const itemTotal = item.price * item.qty;
                total += itemTotal;
                totalItems += item.qty;
                summaryText.push(`${item.qty}x ${item.name} (Rs ${itemTotal})`);

                const row = document.createElement('div');
                row.style.cssText = 'display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.8rem; padding-bottom: 0.8rem; border-bottom: 1px solid #eee;';
                row.innerHTML = `
                    <div>
                        <strong>${item.name}</strong><br>
                        <small style="color: #666;">Rs ${item.price} / unité</small>
                    </div>
                    <div style="display: flex; align-items: center; gap: 8px;">
                        <button type="button" onclick="changeQty(${index}, -1)" style="padding: 2px 8px; cursor: pointer; border: 1px solid #ccc; background: #f9f9f9; border-radius: 4px;">-</button>
                        <span><strong>${item.qty}</strong></span>
                        <button type="button" onclick="changeQty(${index}, 1)" style="padding: 2px 8px; cursor: pointer; border: 1px solid #ccc; background: #f9f9f9; border-radius: 4px;">+</button>
                        <button type="button" onclick="removeItem(${index})" style="margin-left: 5px; color: red; border: none; background: none; cursor: pointer; font-weight: bold;">✕</button>
                    </div>
                `;
                cartContainer.appendChild(row);
            });
        }

        cartTotalEl.textContent = `Rs ${total}`;
        floatingCount.textContent = totalItems;
        floatingTotal.textContent = `Rs ${total}`;

        orderDetailsInput.value = summaryText.join(', ');
        orderTotalInput.value = total;
    }

    document.querySelectorAll('.add-to-cart').forEach(button => {
        button.addEventListener('click', () => {
            const name = button.getAttribute('data-name');
            const price = parseInt(button.getAttribute('data-price'));

            const existing = cart.find(item => item.name === name);
            if (existing) {
                existing.qty += 1;
            } else {
                cart.push({ name, price, qty: 1 });
            }

            const originalText = button.textContent;
            button.textContent = '✓ Ajouté !';
            setTimeout(() => button.textContent = originalText, 1000);

            updateCartUI();
        });
    });

    window.changeQty = function(index, delta) {
        cart[index].qty += delta;
        if (cart[index].qty <= 0) {
            cart.splice(index, 1);
        }
        updateCartUI();
    };

    window.removeItem = function(index) {
        cart.splice(index, 1);
        updateCartUI();
    };

    orderForm.addEventListener('submit', function(e) {
        if (cart.length === 0) {
            e.preventDefault();
            alert('Votre panier est vide ! Veuillez ajouter au moins un article.');
            return;
        }


    });

    // Initialize on page load
    updateCartUI();
});
