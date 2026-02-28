document.addEventListener('DOMContentLoaded', () => {
    setupAddToCartButtons();
    setupCheckoutValidation();
    setupCartAjaxUpdate();
});

function setupAddToCartButtons() {
    const buttons = document.querySelectorAll('.js-add-to-cart');
    const cartCountEl = document.getElementById('cart-count');

    buttons.forEach(btn => {
        btn.addEventListener('click', async (e) => {
            e.preventDefault();
            const bookId = btn.dataset.bookId;

            try {
                const resp = await fetch('/api/cart/add/', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'X-CSRFToken': getCsrfToken(),
                    },
                    body: JSON.stringify({ book_id: bookId, quantity: 1 }),
                });

                if (resp.status === 403) {
                    alert('Musisz być zalogowany, aby dodać książkę do koszyka.');
                    return;
                }

                const data = await resp.json();
                if (data && data.items) {
                    const newCount = data.items.reduce((acc, item) => acc + item.quantity, 0);
                    if (cartCountEl) {
                        cartCountEl.textContent = newCount;
                    }
                }
            } catch (err) {
                console.error('Błąd przy dodawaniu do koszyka', err);
            }
        });
    });
}

function getCsrfToken() {
    const name = 'csrftoken';
    const cookies = document.cookie ? document.cookie.split(';') : [];
    for (let cookie of cookies) {
        cookie = cookie.trim();
        if (cookie.startsWith(name + '=')) {
            return decodeURIComponent(cookie.substring(name.length + 1));
        }
    }
    return '';
}

function setupCheckoutValidation() {
    const form = document.querySelector('.js-validate-checkout');
    if (!form) return;

    form.addEventListener('submit', (e) => {
        let valid = true;
        clearFieldErrors(form);

        const fullName = form.querySelector('input[name="full_name"]');
        const email = form.querySelector('input[name="email"]');
        const address = form.querySelector('input[name="address"]');
        const city = form.querySelector('input[name="city"]');
        const postalCode = form.querySelector('input[name="postal_code"]');
        const agree = form.querySelector('input[name="agree_terms"]');

        if (!fullName.value.trim()) {
            showFieldError(fullName, 'Podaj imię i nazwisko.');
            valid = false;
        }
        if (!validateEmail(email.value)) {
            showFieldError(email, 'Podaj poprawny adres e-mail.');
            valid = false;
        }
        if (!address.value.trim()) {
            showFieldError(address, 'Podaj adres.');
            valid = false;
        }
        if (!city.value.trim()) {
            showFieldError(city, 'Podaj miasto.');
            valid = false;
        }
        if (!postalCode.value.trim()) {
            showFieldError(postalCode, 'Podaj kod pocztowy.');
            valid = false;
        }
        if (!agree.checked) {
            showFieldError(agree, 'Musisz zaakceptować regulamin.');
            valid = false;
        }

        if (!valid) {
            e.preventDefault();
        }
    });
}

function setupCartAjaxUpdate() {
    const forms = document.querySelectorAll('.js-cart-update-form');
    forms.forEach(form => {
        form.addEventListener('submit', (e) => {
        });
    });
}

function validateEmail(value) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(value);
}

function clearFieldErrors(form) {
    form.querySelectorAll('.field-error').forEach(el => el.classList.remove('field-error'));
    form.querySelectorAll('.field-error-message').forEach(el => el.remove());
}

function showFieldError(input, message) {
    const field = input.closest('.form__row') || input.parentElement;
    input.classList.add('field-error');
    const msg = document.createElement('div');
    msg.className = 'field-error-message';
    msg.textContent = message;
    field.appendChild(msg);
}

document.querySelectorAll(".qty-control").forEach(control => {
    const itemId = control.dataset.itemId;
    const minusBtn = control.querySelector(".qty-minus");
    const plusBtn = control.querySelector(".qty-plus");
    const valueEl = control.querySelector(".qty-value");

    function updateQty(delta) {
        fetch("/cart/update-qty/", {
            method: "POST",
            headers: {
                "X-CSRFToken": getCsrfToken(),
                "Content-Type": "application/x-www-form-urlencoded"
            },
            body: `item_id=${itemId}&delta=${delta}`
        })
        .then(res => res.json())
        .then(data => {
            if (data.quantity === 0) {
                location.reload(); // usuń wiersz
            } else {
                valueEl.textContent = data.quantity;
                location.reload(); // prosto i stabilnie
            }
        });
    }

    minusBtn.addEventListener("click", () => updateQty(-1));
    plusBtn.addEventListener("click", () => updateQty(1));
});

