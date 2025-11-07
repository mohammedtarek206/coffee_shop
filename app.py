"""
نظام إدارة الكوفي شوب والمطعم - القنصل

المطور: محمد طارق
الهاتف: 01284621015
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for, send_file
import sqlite3
import json
from datetime import datetime
import os
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter
from io import BytesIO

app = Flask(__name__)
# Secret key - في الإنتاج استخدم قيمة عشوائية آمنة
# يمكنك توليدها باستخدام: import secrets; secrets.token_hex(32)
app.secret_key = os.environ.get('SECRET_KEY', 'your-secret-key-change-this-in-production-please-use-secrets-token-hex')

DATABASE = 'coffee_shop.db'

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    
    # جدول المنتجات
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name_ar TEXT NOT NULL,
            name_en TEXT,
            category TEXT NOT NULL,
            subcategory TEXT,
            price REAL NOT NULL,
            description TEXT,
            image TEXT,
            available INTEGER DEFAULT 1
        )
    ''')
    
    # جدول الطلبات
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            phone TEXT NOT NULL,
            address TEXT,
            payment_method TEXT NOT NULL,
            total_price REAL NOT NULL,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # جدول عناصر الطلب
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    ''')
    
    # جدول الأدمن
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS admin (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    
    # إنشاء حساب أدمن افتراضي
    cursor.execute('SELECT COUNT(*) FROM admin')
    if cursor.fetchone()[0] == 0:
        cursor.execute('INSERT INTO admin (username, password) VALUES (?, ?)', 
                      ('admin', 'admin123'))
    
    conn.commit()
    conn.close()

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/menu')
def menu():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products WHERE available = 1 ORDER BY category, subcategory, name_ar')
    products = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return render_template('menu.html', products=products)

@app.route('/cart')
def cart():
    return render_template('cart.html')

@app.route('/order', methods=['GET', 'POST'])
def order():
    if request.method == 'POST':
        data = request.json
        conn = get_db()
        cursor = conn.cursor()
        
        # إنشاء الطلب
        cursor.execute('''
            INSERT INTO orders (customer_name, phone, address, payment_method, total_price, status)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (data['name'], data['phone'], data.get('address', ''), 
              data['payment_method'], data['total'], 'pending'))
        
        order_id = cursor.lastrowid
        
        # إضافة عناصر الطلب
        for item in data['items']:
            cursor.execute('''
                INSERT INTO order_items (order_id, product_id, quantity, price)
                VALUES (?, ?, ?, ?)
            ''', (order_id, item['id'], item['quantity'], item['price']))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'order_id': order_id})
    
    return render_template('order.html')

@app.route('/admin')
def admin():
    if 'admin_logged_in' not in session:
        return redirect(url_for('admin_login'))
    return render_template('admin.html')

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM admin WHERE username = ? AND password = ?', 
                      (username, password))
        admin = cursor.fetchone()
        conn.close()
        
        if admin:
            session['admin_logged_in'] = True
            return redirect(url_for('admin'))
        else:
            return render_template('admin_login.html', error='اسم المستخدم أو كلمة المرور غير صحيحة')
    
    return render_template('admin_login.html')

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    return redirect(url_for('admin_login'))

@app.route('/admin/invoice/<int:order_id>')
def invoice(order_id):
    """عرض فاتورة الطلب"""
    if 'admin_logged_in' not in session:
        return redirect(url_for('admin_login'))
    
    conn = get_db()
    cursor = conn.cursor()
    
    # جلب بيانات الطلب
    cursor.execute('SELECT * FROM orders WHERE id = ?', (order_id,))
    order_row = cursor.fetchone()
    
    if not order_row:
        conn.close()
        return "الطلب غير موجود", 404
    
    order = dict(order_row)
    
    # تنسيق التاريخ
    if order.get('created_at'):
        try:
            if isinstance(order['created_at'], str):
                dt = datetime.strptime(order['created_at'], '%Y-%m-%d %H:%M:%S')
            else:
                dt = datetime.fromisoformat(str(order['created_at']).replace('Z', '+00:00'))
            order['created_at'] = dt.strftime('%Y-%m-%d %H:%M:%S')
        except:
            order['created_at'] = str(order['created_at'])
    
    # جلب عناصر الطلب
    cursor.execute('''
        SELECT oi.quantity, oi.price, COALESCE(p.name_ar, 'منتج محذوف') as name
        FROM order_items oi
        LEFT JOIN products p ON oi.product_id = p.id
        WHERE oi.order_id = ?
        ORDER BY oi.id
    ''', (order_id,))
    
    order_items = []
    for row in cursor.fetchall():
        order_items.append({
            'name': row[2],
            'quantity': row[0],
            'price': float(row[1])
        })
    
    conn.close()
    
    return render_template('invoice.html', order=order, order_items=order_items)

# API Routes
@app.route('/api/products', methods=['GET'])
def get_products():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products WHERE available = 1 ORDER BY category, subcategory, name_ar')
    products = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(products)

@app.route('/api/orders', methods=['GET'])
def get_orders():
    if 'admin_logged_in' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    conn = get_db()
    cursor = conn.cursor()
    
    # استعلام محسّن لجلب الطلبات مع العناصر
    cursor.execute('''
        SELECT o.*, 
               GROUP_CONCAT(
                   oi.product_id || ':' || oi.quantity || ':' || COALESCE(p.name_ar, 'منتج محذوف'), 
                   '|'
               ) as items
        FROM orders o
        LEFT JOIN order_items oi ON o.id = oi.order_id
        LEFT JOIN products p ON oi.product_id = p.id
        GROUP BY o.id
        ORDER BY o.created_at DESC
    ''')
    
    orders = []
    for row in cursor.fetchall():
        order_dict = dict(row)
        # معالجة العناصر
        items_str = order_dict.get('items', '')
        items = []
        if items_str:
            for item in items_str.split('|'):
                if not item:
                    continue
                parts = item.split(':')
                if len(parts) >= 3:
                    items.append({
                        'product_id': int(parts[0]) if parts[0].isdigit() else parts[0],
                        'quantity': int(parts[1]) if parts[1].isdigit() else parts[1],
                        'name': ':'.join(parts[2:])
                    })
        order_dict['items'] = items
        # تحويل التاريخ إلى نص
        if order_dict.get('created_at'):
            order_dict['created_at'] = str(order_dict['created_at'])
        orders.append(order_dict)
    
    conn.close()
    return jsonify(orders)

@app.route('/api/orders/<int:order_id>/status', methods=['PUT'])
def update_order_status(order_id):
    if 'admin_logged_in' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    data = request.json
    new_status = data.get('status')
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('UPDATE orders SET status = ? WHERE id = ?', (new_status, order_id))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

@app.route('/api/products', methods=['POST'])
def add_product():
    if 'admin_logged_in' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    data = request.json
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO products (name_ar, name_en, category, subcategory, price, description, image, available)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (data['name_ar'], data.get('name_en'), data['category'], 
          data.get('subcategory'), data['price'], data.get('description'), 
          data.get('image'), data.get('available', 1)))
    
    conn.commit()
    product_id = cursor.lastrowid
    conn.close()
    
    return jsonify({'success': True, 'id': product_id})

@app.route('/api/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    if 'admin_logged_in' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    data = request.json
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE products 
        SET name_ar = ?, name_en = ?, category = ?, subcategory = ?, 
            price = ?, description = ?, image = ?, available = ?
        WHERE id = ?
    ''', (data['name_ar'], data.get('name_en'), data['category'], 
          data.get('subcategory'), data['price'], data.get('description'), 
          data.get('image'), data.get('available', 1), product_id))
    
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

@app.route('/api/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    if 'admin_logged_in' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    conn = get_db()
    cursor = conn.cursor()
    
    # التحقق من وجود المنتج
    cursor.execute('SELECT id FROM products WHERE id = ?', (product_id,))
    if not cursor.fetchone():
        conn.close()
        return jsonify({'error': 'Product not found'}), 404
    
    # حذف المنتج (soft delete)
    cursor.execute('UPDATE products SET available = 0 WHERE id = ?', (product_id,))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """إحصائيات للمشرف"""
    if 'admin_logged_in' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    conn = get_db()
    cursor = conn.cursor()
    
    # عدد الطلبات
    cursor.execute('SELECT COUNT(*) FROM orders')
    total_orders = cursor.fetchone()[0]
    
    # الطلبات قيد الانتظار
    cursor.execute('SELECT COUNT(*) FROM orders WHERE status = ?', ('pending',))
    pending_orders = cursor.fetchone()[0]
    
    # الطلبات قيد التحضير
    cursor.execute('SELECT COUNT(*) FROM orders WHERE status = ?', ('preparing',))
    preparing_orders = cursor.fetchone()[0]
    
    # إجمالي المبيعات
    cursor.execute('SELECT SUM(total_price) FROM orders WHERE status = ?', ('delivered',))
    total_sales = cursor.fetchone()[0] or 0
    
    # عدد المنتجات
    cursor.execute('SELECT COUNT(*) FROM products WHERE available = 1')
    total_products = cursor.fetchone()[0]
    
    conn.close()
    
    return jsonify({
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'preparing_orders': preparing_orders,
        'total_sales': float(total_sales),
        'total_products': total_products
    })

@app.route('/admin/export/orders', methods=['GET'])
def export_orders():
    """تصدير الطلبات إلى Excel"""
    if 'admin_logged_in' not in session:
        return redirect(url_for('admin_login'))
    
    conn = get_db()
    cursor = conn.cursor()
    
    # جلب جميع الطلبات مع تفاصيل العناصر
    cursor.execute('''
        SELECT o.id, o.customer_name, o.phone, o.address, o.payment_method, 
               o.total_price, o.status, o.created_at
        FROM orders o
        ORDER BY o.created_at DESC
    ''')
    orders = cursor.fetchall()
    
    # إنشاء ملف Excel
    wb = Workbook()
    ws = wb.active
    ws.title = "الطلبات"
    
    # تنسيق العنوان
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=12)
    
    # رؤوس الأعمدة
    headers = ['رقم الطلب', 'اسم العميل', 'رقم الهاتف', 'العنوان', 'طريقة الدفع', 
               'الإجمالي', 'الحالة', 'تاريخ الطلب', 'المنتجات']
    ws.append(headers)
    
    # تنسيق رؤوس الأعمدة
    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_num)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # إضافة البيانات
    for order in orders:
        order_id = order[0]
        
        # جلب عناصر الطلب
        cursor.execute('''
            SELECT p.name_ar, oi.quantity, oi.price
            FROM order_items oi
            LEFT JOIN products p ON oi.product_id = p.id
            WHERE oi.order_id = ?
        ''', (order_id,))
        items = cursor.fetchall()
        
        # تنسيق المنتجات
        items_text = ', '.join([f"{item[0]} (×{item[1]})" for item in items])
        
        # حالة الطلب بالعربي
        status_map = {
            'pending': 'قيد الانتظار',
            'preparing': 'قيد التحضير',
            'delivered': 'تم التسليم'
        }
        status_ar = status_map.get(order[6], order[6])
        
        # طريقة الدفع بالعربي
        payment_map = {
            'cash': 'كاش',
            'online': 'أونلاين'
        }
        payment_ar = payment_map.get(order[4], order[4])
        
        row = [
            order[0],  # رقم الطلب
            order[1],  # اسم العميل
            order[2],  # رقم الهاتف
            order[3] or '',  # العنوان
            payment_ar,  # طريقة الدفع
            order[5],  # الإجمالي
            status_ar,  # الحالة
            str(order[7]) if order[7] else '',  # تاريخ الطلب
            items_text  # المنتجات
        ]
        ws.append(row)
    
    # ضبط عرض الأعمدة
    column_widths = [12, 20, 15, 30, 15, 12, 15, 20, 50]
    for col_num, width in enumerate(column_widths, 1):
        ws.column_dimensions[get_column_letter(col_num)].width = width
    
    # محاذاة البيانات
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(horizontal='right', vertical='center')
    
    conn.close()
    
    # حفظ في BytesIO
    output = BytesIO()
    wb.save(output)
    output.seek(0)
    
    # اسم الملف مع التاريخ
    filename = f"الطلبات_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    
    return send_file(
        output,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        as_attachment=True,
        download_name=filename
    )

@app.route('/admin/export/products', methods=['GET'])
def export_products():
    """تصدير المنتجات إلى Excel"""
    if 'admin_logged_in' not in session:
        return redirect(url_for('admin_login'))
    
    conn = get_db()
    cursor = conn.cursor()
    
    # جلب جميع المنتجات
    cursor.execute('''
        SELECT id, name_ar, name_en, category, subcategory, price, description, available
        FROM products
        ORDER BY category, subcategory, name_ar
    ''')
    products = cursor.fetchall()
    
    # إنشاء ملف Excel
    wb = Workbook()
    ws = wb.active
    ws.title = "المنتجات"
    
    # تنسيق العنوان
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=12)
    
    # رؤوس الأعمدة
    headers = ['رقم المنتج', 'الاسم بالعربي', 'الاسم بالإنجليزي', 'الفئة', 'الفئة الفرعية', 
               'السعر', 'الوصف', 'متاح']
    ws.append(headers)
    
    # تنسيق رؤوس الأعمدة
    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_num)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # إضافة البيانات
    for product in products:
        available_text = 'نعم' if product[7] else 'لا'
        row = [
            product[0],  # رقم المنتج
            product[1],  # الاسم بالعربي
            product[2] or '',  # الاسم بالإنجليزي
            product[3],  # الفئة
            product[4] or '',  # الفئة الفرعية
            product[5],  # السعر
            product[6] or '',  # الوصف
            available_text  # متاح
        ]
        ws.append(row)
    
    # ضبط عرض الأعمدة
    column_widths = [12, 30, 25, 15, 20, 12, 40, 10]
    for col_num, width in enumerate(column_widths, 1):
        ws.column_dimensions[get_column_letter(col_num)].width = width
    
    # محاذاة البيانات
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(horizontal='right', vertical='center')
    
    conn.close()
    
    # حفظ في BytesIO
    output = BytesIO()
    wb.save(output)
    output.seek(0)
    
    # اسم الملف مع التاريخ
    filename = f"المنتجات_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    
    return send_file(
        output,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        as_attachment=True,
        download_name=filename
    )

@app.route('/admin/export/all', methods=['GET'])
def export_all():
    """تصدير جميع البيانات (الطلبات والمنتجات) في ملف Excel واحد"""
    if 'admin_logged_in' not in session:
        return redirect(url_for('admin_login'))
    
    conn = get_db()
    cursor = conn.cursor()
    
    # إنشاء ملف Excel
    wb = Workbook()
    
    # ========== ورقة الطلبات ==========
    ws_orders = wb.active
    ws_orders.title = "الطلبات"
    
    # تنسيق العنوان
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=12)
    
    # رؤوس الأعمدة للطلبات
    headers_orders = ['رقم الطلب', 'اسم العميل', 'رقم الهاتف', 'العنوان', 'طريقة الدفع', 
                      'الإجمالي', 'الحالة', 'تاريخ الطلب', 'المنتجات']
    ws_orders.append(headers_orders)
    
    # تنسيق رؤوس الأعمدة
    for col_num, header in enumerate(headers_orders, 1):
        cell = ws_orders.cell(row=1, column=col_num)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # جلب الطلبات
    cursor.execute('''
        SELECT o.id, o.customer_name, o.phone, o.address, o.payment_method, 
               o.total_price, o.status, o.created_at
        FROM orders o
        ORDER BY o.created_at DESC
    ''')
    orders = cursor.fetchall()
    
    # إضافة بيانات الطلبات
    status_map = {'pending': 'قيد الانتظار', 'preparing': 'قيد التحضير', 'delivered': 'تم التسليم'}
    payment_map = {'cash': 'كاش', 'online': 'أونلاين'}
    
    for order in orders:
        order_id = order[0]
        cursor.execute('''
            SELECT p.name_ar, oi.quantity, oi.price
            FROM order_items oi
            LEFT JOIN products p ON oi.product_id = p.id
            WHERE oi.order_id = ?
        ''', (order_id,))
        items = cursor.fetchall()
        items_text = ', '.join([f"{item[0]} (×{item[1]})" for item in items])
        
        row = [
            order[0],
            order[1],
            order[2],
            order[3] or '',
            payment_map.get(order[4], order[4]),
            order[5],
            status_map.get(order[6], order[6]),
            str(order[7]) if order[7] else '',
            items_text
        ]
        ws_orders.append(row)
    
    # ضبط عرض أعمدة الطلبات
    column_widths_orders = [12, 20, 15, 30, 15, 12, 15, 20, 50]
    for col_num, width in enumerate(column_widths_orders, 1):
        ws_orders.column_dimensions[get_column_letter(col_num)].width = width
    
    # ========== ورقة المنتجات ==========
    ws_products = wb.create_sheet("المنتجات")
    
    # رؤوس الأعمدة للمنتجات
    headers_products = ['رقم المنتج', 'الاسم بالعربي', 'الاسم بالإنجليزي', 'الفئة', 'الفئة الفرعية', 
                        'السعر', 'الوصف', 'متاح']
    ws_products.append(headers_products)
    
    # تنسيق رؤوس الأعمدة
    for col_num, header in enumerate(headers_products, 1):
        cell = ws_products.cell(row=1, column=col_num)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # جلب المنتجات
    cursor.execute('''
        SELECT id, name_ar, name_en, category, subcategory, price, description, available
        FROM products
        ORDER BY category, subcategory, name_ar
    ''')
    products = cursor.fetchall()
    
    # إضافة بيانات المنتجات
    for product in products:
        available_text = 'نعم' if product[7] else 'لا'
        row = [
            product[0], product[1], product[2] or '', product[3], 
            product[4] or '', product[5], product[6] or '', available_text
        ]
        ws_products.append(row)
    
    # ضبط عرض أعمدة المنتجات
    column_widths_products = [12, 30, 25, 15, 20, 12, 40, 10]
    for col_num, width in enumerate(column_widths_products, 1):
        ws_products.column_dimensions[get_column_letter(col_num)].width = width
    
    # محاذاة جميع البيانات
    for ws in [ws_orders, ws_products]:
        for row in ws.iter_rows(min_row=2):
            for cell in row:
                cell.alignment = Alignment(horizontal='right', vertical='center')
    
    conn.close()
    
    # حفظ في BytesIO
    output = BytesIO()
    wb.save(output)
    output.seek(0)
    
    # اسم الملف مع التاريخ
    filename = f"جميع_البيانات_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    
    return send_file(
        output,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        as_attachment=True,
        download_name=filename
    )

if __name__ == '__main__':
    # تهيئة قاعدة البيانات
    init_db()
    
    # التحقق من وجود منتجات، وإذا لم تكن موجودة، إضافة المنتجات
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM products')
    product_count = cursor.fetchone()[0]
    conn.close()
    
    if product_count == 0:
        print("⚠️  لا توجد منتجات في قاعدة البيانات!")
        print("📦 جاري إضافة المنتجات تلقائياً...")
        try:
            import subprocess
            import sys
            result = subprocess.run([sys.executable, 'init_products.py'], 
                                  capture_output=True, text=True, encoding='utf-8')
            if result.returncode == 0:
                print("✅ تم إضافة المنتجات بنجاح!")
            else:
                print(f"❌ خطأ: {result.stderr}")
                print("   يرجى تشغيل: python init_products.py يدوياً")
        except Exception as e:
            print(f"❌ خطأ في إضافة المنتجات: {e}")
            print("   يرجى تشغيل: python init_products.py يدوياً")
    else:
        print(f"✅ قاعدة البيانات جاهزة ({product_count} منتج)")
    
    # التحقق من أننا في بيئة تطوير (ليس PythonAnywhere)
    if os.environ.get('PYTHONANYWHERE_SITE') is None:
        print("\n🚀 السيرفر يعمل على: http://localhost:5000")
        print("📱 للعملاء: http://localhost:5000")
        print("🔐 للأدمن: http://localhost:5000/admin/login")
        print("   (admin / admin123)\n")
        
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        # في PythonAnywhere، لا نحتاج لتشغيل السيرفر يدوياً
        print("✅ التطبيق جاهز على PythonAnywhere")

