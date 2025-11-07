// Order JavaScript
let cart = JSON.parse(localStorage.getItem('cart')) || [];

document.addEventListener('DOMContentLoaded', function() {
    if (cart.length === 0) {
        window.location.href = '/cart';
        return;
    }
    
    displayOrderSummary();
    
    document.getElementById('order-form').addEventListener('submit', function(e) {
        e.preventDefault();
        submitOrder();
    });
});

function displayOrderSummary() {
    const container = document.getElementById('order-items-summary');
    const totalEl = document.getElementById('order-total');
    
    container.innerHTML = '';
    let total = 0;
    
    cart.forEach(item => {
        const itemTotal = item.price * item.quantity;
        total += itemTotal;
        
        const summaryItem = document.createElement('div');
        summaryItem.className = 'summary-item';
        summaryItem.innerHTML = `
            <span>${item.name} × ${item.quantity}</span>
            <span>${itemTotal.toFixed(2)} جنيه</span>
        `;
        container.appendChild(summaryItem);
    });
    
    totalEl.textContent = total.toFixed(2);
}

function submitOrder() {
    const form = document.getElementById('order-form');
    const formData = new FormData(form);
    
    const orderData = {
        name: formData.get('name'),
        phone: formData.get('phone'),
        address: formData.get('address') || '',
        payment_method: formData.get('payment_method'),
        total: parseFloat(document.getElementById('order-total').textContent),
        items: cart.map(item => ({
            id: item.id,
            name: item.name,
            quantity: item.quantity,
            price: item.price
        }))
    };
    
    fetch('/order', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(orderData)
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            // Clear cart
            localStorage.removeItem('cart');
            
            // Show success message
            document.getElementById('order-form').style.display = 'none';
            document.getElementById('success-message').style.display = 'block';
            document.getElementById('order-id').textContent = data.order_id;
        } else {
            alert('حدث خطأ أثناء تأكيد الطلب. يرجى المحاولة مرة أخرى.');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('حدث خطأ أثناء تأكيد الطلب. يرجى المحاولة مرة أخرى.');
    });
}

