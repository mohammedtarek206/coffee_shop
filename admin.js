// Admin JavaScript
document.addEventListener('DOMContentLoaded', function() {
    // Tab switching
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            const tab = this.getAttribute('data-tab');
            switchTab(tab);
        });
    });
    
    // Status filters
    document.querySelectorAll('.status-filter').forEach(btn => {
        btn.addEventListener('click', function() {
            document.querySelectorAll('.status-filter').forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            const status = this.getAttribute('data-status');
            loadOrders(status);
        });
    });
    
    // Product form
    document.getElementById('product-form').addEventListener('submit', function(e) {
        e.preventDefault();
        saveProduct();
    });
    
    // Add product button
    document.getElementById('add-product-btn').addEventListener('click', function() {
        openProductModal();
    });
    
    // Close modal
    document.querySelector('.close').addEventListener('click', closeModal);
    window.onclick = function(event) {
        const modal = document.getElementById('product-modal');
        if (event.target === modal) {
            closeModal();
        }
    };
    
    // Load initial data
    loadOrders('all');
    loadProducts();
});

function switchTab(tab) {
    document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
    document.querySelectorAll('.admin-tab').forEach(t => t.classList.remove('active'));
    
    document.querySelector(`[data-tab="${tab}"]`).classList.add('active');
    document.getElementById(`${tab}-tab`).classList.add('active');
}

function loadOrders(status = 'all') {
    fetch('/api/orders')
        .then(response => response.json())
        .then(orders => {
            let filteredOrders = orders;
            if (status !== 'all') {
                filteredOrders = orders.filter(order => order.status === status);
            }
            displayOrders(filteredOrders);
        })
        .catch(error => {
            console.error('Error loading orders:', error);
        });
}

function displayOrders(orders) {
    const container = document.getElementById('orders-list');
    container.innerHTML = '';
    
    if (orders.length === 0) {
        container.innerHTML = '<p style="text-align: center; padding: 2rem; color: #666;">لا توجد طلبات</p>';
        return;
    }
    
    orders.forEach(order => {
        const orderCard = document.createElement('div');
        orderCard.className = 'order-card';
        
        const statusClass = order.status || 'pending';
        const statusText = {
            'pending': 'قيد الانتظار',
            'preparing': 'قيد التحضير',
            'delivered': 'تم التسليم'
        };
        
        orderCard.innerHTML = `
            <div class="order-header">
                <div>
                    <span class="order-id">طلب #${order.id}</span>
                    <span class="order-status ${statusClass}">${statusText[statusClass] || order.status}</span>
                </div>
                <div>${new Date(order.created_at).toLocaleString('ar-EG')}</div>
            </div>
            <div class="order-info">
                <p><strong>الاسم:</strong> ${order.customer_name}</p>
                <p><strong>الهاتف:</strong> ${order.phone}</p>
                ${order.address ? `<p><strong>العنوان:</strong> ${order.address}</p>` : ''}
                <p><strong>طريقة الدفع:</strong> ${order.payment_method === 'cash' ? 'كاش' : 'أونلاين'}</p>
                <p><strong>الإجمالي:</strong> ${order.total_price} جنيه</p>
            </div>
            <div class="order-items-list">
                <strong>المنتجات:</strong>
                ${formatOrderItems(order.items)}
            </div>
            <div class="order-actions">
                <a href="/admin/invoice/${order.id}" target="_blank" class="btn btn-primary btn-small" style="text-decoration: none; margin-left: 0.5rem;">
                    🧾 عرض الفاتورة
                </a>
                <select class="status-select" onchange="updateOrderStatus(${order.id}, this.value)">
                    <option value="pending" ${order.status === 'pending' ? 'selected' : ''}>قيد الانتظار</option>
                    <option value="preparing" ${order.status === 'preparing' ? 'selected' : ''}>قيد التحضير</option>
                    <option value="delivered" ${order.status === 'delivered' ? 'selected' : ''}>تم التسليم</option>
                </select>
            </div>
        `;
        
        container.appendChild(orderCard);
    });
}

function formatOrderItems(items) {
    if (!items || items.length === 0) return '<p>لا توجد منتجات</p>';
    
    if (typeof items === 'string') {
        // Handle string format from database
        return items.split('|').map(item => {
            const parts = item.split(':');
            if (parts.length >= 3) {
                return `<div class="order-item"><span>${parts[2]}</span><span>× ${parts[1]}</span></div>`;
            }
            return '';
        }).join('');
    }
    
    return items.map(item => 
        `<div class="order-item"><span>${item.name || item.product_id}</span><span>× ${item.quantity}</span></div>`
    ).join('');
}

function updateOrderStatus(orderId, newStatus) {
    fetch(`/api/orders/${orderId}/status`, {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ status: newStatus })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            loadOrders(document.querySelector('.status-filter.active').getAttribute('data-status'));
        }
    })
    .catch(error => {
        console.error('Error updating order status:', error);
        alert('حدث خطأ أثناء تحديث حالة الطلب');
    });
}

function loadProducts() {
    fetch('/api/products')
        .then(response => response.json())
        .then(products => {
            displayProducts(products);
        })
        .catch(error => {
            console.error('Error loading products:', error);
        });
}

function displayProducts(products) {
    const container = document.getElementById('products-list');
    container.innerHTML = '';
    
    if (products.length === 0) {
        container.innerHTML = '<p style="text-align: center; padding: 2rem; color: #666;">لا توجد منتجات</p>';
        return;
    }
    
    products.forEach(product => {
        const productCard = document.createElement('div');
        productCard.className = 'product-card';
        productCard.innerHTML = `
            <h3>${product.name_ar}</h3>
            <div class="category">${product.category} - ${product.subcategory || ''}</div>
            <div class="price">${product.price} جنيه</div>
            ${product.description ? `<p style="color: #666; margin-bottom: 1rem;">${product.description}</p>` : ''}
            <div class="product-actions">
                <button class="btn btn-primary btn-small" onclick="editProduct(${product.id})">تعديل</button>
                <button class="btn btn-secondary btn-small" onclick="deleteProduct(${product.id})">حذف</button>
            </div>
        `;
        container.appendChild(productCard);
    });
}

function openProductModal(productId = null) {
    const modal = document.getElementById('product-modal');
    const form = document.getElementById('product-form');
    const title = document.getElementById('modal-title');
    
    if (productId) {
        // Edit mode
        title.textContent = 'تعديل منتج';
        fetch(`/api/products`)
            .then(response => response.json())
            .then(products => {
                const product = products.find(p => p.id === productId);
                if (product) {
                    document.getElementById('product-id').value = product.id;
                    document.getElementById('product-name-ar').value = product.name_ar;
                    document.getElementById('product-category').value = product.category;
                    document.getElementById('product-subcategory').value = product.subcategory || '';
                    document.getElementById('product-price').value = product.price;
                    document.getElementById('product-description').value = product.description || '';
                }
            });
    } else {
        // Add mode
        title.textContent = 'إضافة منتج جديد';
        form.reset();
        document.getElementById('product-id').value = '';
    }
    
    modal.style.display = 'block';
}

function closeModal() {
    document.getElementById('product-modal').style.display = 'none';
}

function saveProduct() {
    const productId = document.getElementById('product-id').value;
    const productData = {
        name_ar: document.getElementById('product-name-ar').value,
        category: document.getElementById('product-category').value,
        subcategory: document.getElementById('product-subcategory').value,
        price: parseFloat(document.getElementById('product-price').value),
        description: document.getElementById('product-description').value
    };
    
    const url = productId ? `/api/products/${productId}` : '/api/products';
    const method = productId ? 'PUT' : 'POST';
    
    fetch(url, {
        method: method,
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(productData)
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            closeModal();
            loadProducts();
        }
    })
    .catch(error => {
        console.error('Error saving product:', error);
        alert('حدث خطأ أثناء حفظ المنتج');
    });
}

function editProduct(productId) {
    openProductModal(productId);
}

function deleteProduct(productId) {
    if (confirm('هل أنت متأكد من حذف هذا المنتج؟')) {
        fetch(`/api/products/${productId}`, {
            method: 'DELETE'
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                loadProducts();
            }
        })
        .catch(error => {
            console.error('Error deleting product:', error);
            alert('حدث خطأ أثناء حذف المنتج');
        });
    }
}

