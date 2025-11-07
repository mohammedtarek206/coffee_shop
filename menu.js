// Menu JavaScript
let cart = JSON.parse(localStorage.getItem('cart')) || [];
let allProducts = []; // حفظ جميع المنتجات للبحث

document.addEventListener('DOMContentLoaded', function() {
    loadProducts();
    updateCartCount();
    
    // Filter buttons
    document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            const category = this.getAttribute('data-category');
            // مسح البحث عند تغيير الفلتر
            const searchInput = document.getElementById('search-input');
            if (searchInput.value.trim()) {
                searchInput.value = '';
                document.getElementById('clear-search').style.display = 'none';
            }
            filterProducts(category);
        });
    });
    
    // Search functionality
    const searchInput = document.getElementById('search-input');
    const clearSearchBtn = document.getElementById('clear-search');
    
    searchInput.addEventListener('input', function() {
        const searchTerm = this.value.trim();
        if (searchTerm.length > 0) {
            clearSearchBtn.style.display = 'block';
            searchProducts(searchTerm);
        } else {
            clearSearchBtn.style.display = 'none';
            // إعادة عرض جميع المنتجات
            displayProducts(allProducts);
            // إعادة تفعيل الفلتر النشط
            const activeFilter = document.querySelector('.filter-btn.active');
            if (activeFilter) {
                filterProducts(activeFilter.getAttribute('data-category'));
            }
        }
    });
    
    clearSearchBtn.addEventListener('click', function() {
        searchInput.value = '';
        this.style.display = 'none';
        displayProducts(allProducts);
        // إعادة تفعيل الفلتر النشط
        const activeFilter = document.querySelector('.filter-btn.active');
        if (activeFilter) {
            filterProducts(activeFilter.getAttribute('data-category'));
        }
    });
});

function loadProducts() {
    fetch('/api/products')
        .then(response => response.json())
        .then(products => {
            allProducts = products; // حفظ جميع المنتجات
            displayProducts(products);
        })
        .catch(error => {
            console.error('Error loading products:', error);
        });
}

function displayProducts(products) {
    const container = document.getElementById('menu-container');
    container.innerHTML = '';
    
    // Group products by category and subcategory
    const grouped = {};
    products.forEach(product => {
        const cat = product.category || 'أخرى';
        const subcat = product.subcategory || 'عام';
        if (!grouped[cat]) grouped[cat] = {};
        if (!grouped[cat][subcat]) grouped[cat][subcat] = [];
        grouped[cat][subcat].push(product);
    });
    
    // Display grouped products
    Object.keys(grouped).sort().forEach(category => {
        const categoryTitle = document.createElement('h3');
        categoryTitle.className = 'category-title';
        categoryTitle.textContent = category;
        container.appendChild(categoryTitle);
        
        Object.keys(grouped[category]).sort().forEach(subcategory => {
            const subcatTitle = document.createElement('h4');
            subcatTitle.className = 'subcategory-title';
            subcatTitle.textContent = subcategory;
            container.appendChild(subcatTitle);
            
            grouped[category][subcategory].forEach(product => {
                const item = createProductCard(product);
                container.appendChild(item);
            });
        });
    });
}

function createProductCard(product) {
    const item = document.createElement('div');
    item.className = 'menu-item';
    item.setAttribute('data-category', product.category);
    
    item.innerHTML = `
        <h3>${product.name_ar}</h3>
        <div class="subcategory">${product.subcategory || ''}</div>
        ${product.description ? `<div class="description">${product.description}</div>` : '<div class="description"></div>'}
        <div class="menu-item-footer">
            <span class="price">${product.price}</span>
            <button class="add-to-cart-btn" onclick="addToCart(${product.id}, '${product.name_ar.replace(/'/g, "\\'")}', ${product.price})">
                🛒 أضف للسلة
            </button>
        </div>
    `;
    
    return item;
}

function filterProducts(category) {
    const items = document.querySelectorAll('.menu-item');
    const titles = document.querySelectorAll('.category-title, .subcategory-title');
    
    if (category === 'all') {
        items.forEach(item => item.style.display = 'block');
        titles.forEach(title => title.style.display = 'block');
    } else {
        let showNextTitle = false;
        let lastCategoryTitle = null;
        
        items.forEach(item => {
            const itemCategory = item.getAttribute('data-category');
            if (itemCategory === category) {
                item.style.display = 'block';
                showNextTitle = true;
            } else {
                item.style.display = 'none';
            }
        });
        
        titles.forEach(title => {
            if (title.classList.contains('category-title')) {
                lastCategoryTitle = title;
                const titleCategory = title.textContent.trim();
                if (titleCategory === category) {
                    title.style.display = 'block';
                    showNextTitle = true;
                } else {
                    title.style.display = 'none';
                    showNextTitle = false;
                }
            } else if (title.classList.contains('subcategory-title')) {
                if (showNextTitle && lastCategoryTitle && lastCategoryTitle.style.display !== 'none') {
                    title.style.display = 'block';
                } else {
                    title.style.display = 'none';
                }
            }
        });
    }
}

function addToCart(productId, productName, price) {
    const existingItem = cart.find(item => item.id === productId);
    
    if (existingItem) {
        existingItem.quantity += 1;
    } else {
        cart.push({
            id: productId,
            name: productName,
            price: price,
            quantity: 1
        });
    }
    
    localStorage.setItem('cart', JSON.stringify(cart));
    updateCartCount();
    
    // Show feedback
    const btn = event.target;
    const originalText = btn.textContent;
    btn.textContent = 'تم الإضافة ✓';
    btn.style.background = '#4caf50';
    setTimeout(() => {
        btn.textContent = originalText;
        btn.style.background = '#667eea';
    }, 1000);
}

function updateCartCount() {
    const count = cart.reduce((sum, item) => sum + item.quantity, 0);
    const cartCountEl = document.getElementById('cart-count');
    if (cartCountEl) {
        cartCountEl.textContent = count;
    }
}

function searchProducts(searchTerm) {
    const term = searchTerm.toLowerCase().trim();
    const noResultsEl = document.getElementById('no-results');
    const container = document.getElementById('menu-container');
    
    if (term.length === 0) {
        displayProducts(allProducts);
        noResultsEl.style.display = 'none';
        // إعادة تفعيل الفلتر النشط
        const activeFilter = document.querySelector('.filter-btn.active');
        if (activeFilter) {
            filterProducts(activeFilter.getAttribute('data-category'));
        }
        return;
    }
    
    // البحث في الاسم، الفئة، الفئة الفرعية، والوصف
    const filteredProducts = allProducts.filter(product => {
        const nameMatch = product.name_ar.toLowerCase().includes(term);
        const categoryMatch = (product.category || '').toLowerCase().includes(term);
        const subcategoryMatch = (product.subcategory || '').toLowerCase().includes(term);
        const descriptionMatch = (product.description || '').toLowerCase().includes(term);
        const priceMatch = product.price.toString().includes(term);
        
        return nameMatch || categoryMatch || subcategoryMatch || descriptionMatch || priceMatch;
    });
    
    if (filteredProducts.length > 0) {
        // عرض النتائج بدون عناوين الفئات
        container.innerHTML = '';
        filteredProducts.forEach(product => {
            const item = createProductCard(product);
            container.appendChild(item);
        });
        noResultsEl.style.display = 'none';
    } else {
        container.innerHTML = '';
        noResultsEl.style.display = 'block';
    }
}

