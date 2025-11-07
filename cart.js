// Cart JavaScript
let cart = JSON.parse(localStorage.getItem('cart')) || [];

document.addEventListener('DOMContentLoaded', function() {
    displayCart();
});

function displayCart() {
    const container = document.getElementById('cart-items');
    const checkoutBtn = document.getElementById('checkout-btn');
    
    if (cart.length === 0) {
        container.innerHTML = '<p style="text-align: center; padding: 2rem; color: #666;">السلة فارغة</p>';
        checkoutBtn.disabled = true;
        return;
    }
    
    checkoutBtn.disabled = false;
    container.innerHTML = '';
    
    cart.forEach((item, index) => {
        const cartItem = document.createElement('div');
        cartItem.className = 'cart-item';
        cartItem.innerHTML = `
            <div class="cart-item-info">
                <h3>${item.name}</h3>
                <div class="price">${item.price} جنيه</div>
            </div>
            <div class="cart-item-controls">
                <div class="quantity-controls">
                    <button class="quantity-btn" onclick="decreaseQuantity(${index})">-</button>
                    <span class="quantity">${item.quantity}</span>
                    <button class="quantity-btn" onclick="increaseQuantity(${index})">+</button>
                </div>
                <button class="remove-btn" onclick="removeItem(${index})">حذف</button>
            </div>
            <div class="item-total">${(item.price * item.quantity).toFixed(2)} جنيه</div>
        `;
        container.appendChild(cartItem);
    });
    
    updateTotal();
    
    // Add checkout button event
    checkoutBtn.onclick = function() {
        if (cart.length > 0) {
            window.location.href = '/order';
        }
    };
}

function increaseQuantity(index) {
    cart[index].quantity += 1;
    saveCart();
    displayCart();
}

function decreaseQuantity(index) {
    if (cart[index].quantity > 1) {
        cart[index].quantity -= 1;
        saveCart();
        displayCart();
    }
}

function removeItem(index) {
    if (confirm('هل تريد حذف هذا المنتج من السلة؟')) {
        cart.splice(index, 1);
        saveCart();
        displayCart();
    }
}

function updateTotal() {
    const total = cart.reduce((sum, item) => sum + (item.price * item.quantity), 0);
    const totalEl = document.getElementById('total-price');
    if (totalEl) {
        totalEl.textContent = total.toFixed(2) + ' جنيه';
    }
}

function saveCart() {
    localStorage.setItem('cart', JSON.stringify(cart));
}

