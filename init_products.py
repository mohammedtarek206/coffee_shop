import sqlite3

def init_db():
    """تهيئة قاعدة البيانات"""
    conn = sqlite3.connect('coffee_shop.db')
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
    
    conn.commit()
    conn.close()

def init_products():
    # تهيئة قاعدة البيانات أولاً
    init_db()
    
    conn = sqlite3.connect('coffee_shop.db')
    cursor = conn.cursor()
    
    # حذف المنتجات القديمة (اختياري)
    cursor.execute('DELETE FROM products')
    
    products = [
        # ========== المشروبات الساخنة ==========
        {'name_ar': 'شاي', 'category': 'مشروبات', 'subcategory': 'مشروبات ساخنة', 'price': 10},
        {'name_ar': 'شاي بحليب', 'category': 'مشروبات', 'subcategory': 'مشروبات ساخنة', 'price': 15},
        {'name_ar': 'أعشاب', 'category': 'مشروبات', 'subcategory': 'مشروبات ساخنة', 'price': 16},
        {'name_ar': 'كوكتيل أعشاب', 'category': 'مشروبات', 'subcategory': 'مشروبات ساخنة', 'price': 20},
        {'name_ar': 'قرفة حليب', 'category': 'مشروبات', 'subcategory': 'مشروبات ساخنة', 'price': 20},
        {'name_ar': 'حلبة حليب', 'category': 'مشروبات', 'subcategory': 'مشروبات ساخنة', 'price': 20},
        {'name_ar': 'سحلب سادة', 'category': 'مشروبات', 'subcategory': 'مشروبات ساخنة', 'price': 25},
        {'name_ar': 'سحلب فواكة', 'category': 'مشروبات', 'subcategory': 'مشروبات ساخنة', 'price': 35},
        {'name_ar': 'سحلب مكسرات', 'category': 'مشروبات', 'subcategory': 'مشروبات ساخنة', 'price': 35},
        {'name_ar': 'هوت شوكليت', 'category': 'مشروبات', 'subcategory': 'مشروبات ساخنة', 'price': 25},
        {'name_ar': 'هوت نوتيلا', 'category': 'مشروبات', 'subcategory': 'مشروبات ساخنة', 'price': 30},
        {'name_ar': 'هوت لوتس', 'category': 'مشروبات', 'subcategory': 'مشروبات ساخنة', 'price': 30},
        {'name_ar': 'هوت سيدر', 'category': 'مشروبات', 'subcategory': 'مشروبات ساخنة', 'price': 25},
        
        # ========== مشروبات القهوة ==========
        {'name_ar': 'قهوة تركى صغير', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 18},
        {'name_ar': 'قهوة تركى كبير', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 25},
        {'name_ar': 'قهوة فرنساوى صغير', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 20},
        {'name_ar': 'قهوة فرنساوى كبير', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 30},
        {'name_ar': 'قهوة بندق قطع صغير', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 20},
        {'name_ar': 'قهوة بندق قطع كبير', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 35},
        {'name_ar': 'اسبرسو صغير', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 25},
        {'name_ar': 'اسبرسو كبير', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 35},
        {'name_ar': 'ميكاتو صغير', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 30},
        {'name_ar': 'ميكاتو كبير', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 40},
        {'name_ar': 'كابتشينو صغير', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 35},
        {'name_ar': 'كابتشينو كبير', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 45},
        {'name_ar': 'لاتيه صغير', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 35},
        {'name_ar': 'لاتيه كبير', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 45},
        {'name_ar': 'نسكافيه', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 35},
        {'name_ar': 'هوت موكا', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 50},
        {'name_ar': 'قهوة نوتيلا', 'category': 'مشروبات', 'subcategory': 'مشروبات القهوة', 'price': 25},
        
        # ========== عصائر الفريش ==========
        {'name_ar': 'عصير مانجا', 'category': 'مشروبات', 'subcategory': 'عصائر الفريش', 'price': 30},
        {'name_ar': 'عصير فراولة', 'category': 'مشروبات', 'subcategory': 'عصائر الفريش', 'price': 30},
        {'name_ar': 'عصير جوافة', 'category': 'مشروبات', 'subcategory': 'عصائر الفريش', 'price': 30},
        {'name_ar': 'عصير كنتالوب', 'category': 'مشروبات', 'subcategory': 'عصائر الفريش', 'price': 30},
        {'name_ar': 'عصير بطيخ', 'category': 'مشروبات', 'subcategory': 'عصائر الفريش', 'price': 30},
        {'name_ar': 'موز بحليب', 'category': 'مشروبات', 'subcategory': 'عصائر الفريش', 'price': 30},
        {'name_ar': 'عصير ليمون', 'category': 'مشروبات', 'subcategory': 'عصائر الفريش', 'price': 25},
        {'name_ar': 'ليمون نعناع', 'category': 'مشروبات', 'subcategory': 'عصائر الفريش', 'price': 30},
        {'name_ar': 'عصير بلح', 'category': 'مشروبات', 'subcategory': 'عصائر الفريش', 'price': 35},
        {'name_ar': 'عصير برتقال', 'category': 'مشروبات', 'subcategory': 'عصائر الفريش', 'price': 30},
        {'name_ar': 'كيوى حليب', 'category': 'مشروبات', 'subcategory': 'عصائر الفريش', 'price': 50},
        {'name_ar': 'افوكادو عسل', 'category': 'مشروبات', 'subcategory': 'عصائر الفريش', 'price': 60},
        
        # ========== ميلك شيك ==========
        {'name_ar': 'ميلك شيك فانيليا', 'category': 'مشروبات', 'subcategory': 'ميلك شيك', 'price': 35},
        {'name_ar': 'ميلك شيك شوكليت', 'category': 'مشروبات', 'subcategory': 'ميلك شيك', 'price': 35},
        {'name_ar': 'ميلك شيك مانجا', 'category': 'مشروبات', 'subcategory': 'ميلك شيك', 'price': 35},
        {'name_ar': 'ميلك شيك فراولة', 'category': 'مشروبات', 'subcategory': 'ميلك شيك', 'price': 35},
        {'name_ar': 'ميلك شيك نوتيلا', 'category': 'مشروبات', 'subcategory': 'ميلك شيك', 'price': 45},
        {'name_ar': 'ميلك شيك لوتس', 'category': 'مشروبات', 'subcategory': 'ميلك شيك', 'price': 45},
        {'name_ar': 'ميلك شيك كراميل', 'category': 'مشروبات', 'subcategory': 'ميلك شيك', 'price': 40},
        {'name_ar': 'ميلك شيك بلوبيري', 'category': 'مشروبات', 'subcategory': 'ميلك شيك', 'price': 40},
        {'name_ar': 'ميلك شيك مكس بيري', 'category': 'مشروبات', 'subcategory': 'ميلك شيك', 'price': 40},
        {'name_ar': 'ميلك شيك أوريو', 'category': 'مشروبات', 'subcategory': 'ميلك شيك', 'price': 40},
        {'name_ar': 'ميلك شيك بوريو', 'category': 'مشروبات', 'subcategory': 'ميلك شيك', 'price': 40},
        {'name_ar': 'أوريو ايس', 'category': 'مشروبات', 'subcategory': 'ميلك شيك', 'price': 45},
        
        # ========== زبادي ==========
        {'name_ar': 'زبادي سادة', 'category': 'مشروبات', 'subcategory': 'زبادي', 'price': 30},
        {'name_ar': 'زبادي عسل', 'category': 'مشروبات', 'subcategory': 'زبادي', 'price': 35},
        {'name_ar': 'زبادي فواكه', 'category': 'مشروبات', 'subcategory': 'زبادي', 'price': 40},
        {'name_ar': 'زبادي القنصل', 'category': 'مشروبات', 'subcategory': 'زبادي', 'price': 50},
        
        # ========== مكس صودا ==========
        {'name_ar': 'صن شاين', 'category': 'مشروبات', 'subcategory': 'مكس صودا', 'price': 30},
        {'name_ar': 'سكوتش منت', 'category': 'مشروبات', 'subcategory': 'مكس صودا', 'price': 30},
        {'name_ar': 'بلو صودا', 'category': 'مشروبات', 'subcategory': 'مكس صودا', 'price': 30},
        {'name_ar': 'موهيتو', 'category': 'مشروبات', 'subcategory': 'مكس صودا', 'price': 35},
        {'name_ar': 'بلوبيري صودا', 'category': 'مشروبات', 'subcategory': 'مكس صودا', 'price': 35},
        {'name_ar': 'مكس بيري صودا', 'category': 'مشروبات', 'subcategory': 'مكس صودا', 'price': 35},
        {'name_ar': 'موهيتو مكس', 'category': 'مشروبات', 'subcategory': 'مكس صودا', 'price': 35},
        
        # ========== مكس فريش ==========
        {'name_ar': 'فلوريدا', 'category': 'مشروبات', 'subcategory': 'مكس فريش', 'price': 35},
        {'name_ar': 'مانجا كيوى', 'category': 'مشروبات', 'subcategory': 'مكس فريش', 'price': 55},
        {'name_ar': 'باور هورس', 'category': 'مشروبات', 'subcategory': 'مكس فريش', 'price': 60},
        {'name_ar': 'فياجرا', 'category': 'مشروبات', 'subcategory': 'مكس فريش', 'price': 65},
        
        # ========== ايس كوفي ==========
        {'name_ar': 'ايس لاتيه', 'category': 'مشروبات', 'subcategory': 'ايس كوفي', 'price': 40},
        {'name_ar': 'ايس أمريكانو', 'category': 'مشروبات', 'subcategory': 'ايس كوفي', 'price': 40},
        {'name_ar': 'ايس موكا', 'category': 'مشروبات', 'subcategory': 'ايس كوفي', 'price': 45},
        {'name_ar': 'فرابتشينو فانيليا', 'category': 'مشروبات', 'subcategory': 'ايس كوفي', 'price': 45},
        {'name_ar': 'فرابتشينو شوكليت', 'category': 'مشروبات', 'subcategory': 'ايس كوفي', 'price': 45},
        {'name_ar': 'فرابتشينو نوتيلا', 'category': 'مشروبات', 'subcategory': 'ايس كوفي', 'price': 50},
        {'name_ar': 'فرابتشينو لوتس', 'category': 'مشروبات', 'subcategory': 'ايس كوفي', 'price': 50},
        
        # ========== ايس كريم ==========
        {'name_ar': 'ايس كريم 1 بوله', 'category': 'حلويات', 'subcategory': 'ايس كريم', 'price': 10},
        {'name_ar': 'ايس كريم 2 بوله', 'category': 'حلويات', 'subcategory': 'ايس كريم', 'price': 20},
        {'name_ar': 'ايس كريم 3 بوله', 'category': 'حلويات', 'subcategory': 'ايس كريم', 'price': 25},
        {'name_ar': 'ايس كريم فواكه', 'category': 'حلويات', 'subcategory': 'ايس كريم', 'price': 35},
        {'name_ar': 'ايس كريم مكسرات', 'category': 'حلويات', 'subcategory': 'ايس كريم', 'price': 35},
        {'name_ar': 'فروت سلاط', 'category': 'حلويات', 'subcategory': 'ايس كريم', 'price': 35},
        
        # ========== اسموري ==========
        {'name_ar': 'اسموري مانجا', 'category': 'حلويات', 'subcategory': 'اسموري', 'price': 35},
        {'name_ar': 'اسموري فراولة', 'category': 'حلويات', 'subcategory': 'اسموري', 'price': 35},
        {'name_ar': 'اسموري بطيخ', 'category': 'حلويات', 'subcategory': 'اسموري', 'price': 35},
        {'name_ar': 'اسموري ليمون نعناع', 'category': 'حلويات', 'subcategory': 'اسموري', 'price': 35},
        {'name_ar': 'اسموري بلوبيري', 'category': 'حلويات', 'subcategory': 'اسموري', 'price': 35},
        
        # ========== البان كيك ==========
        {'name_ar': 'بان كيك نوتيلا صغير', 'category': 'حلويات', 'subcategory': 'البان كيك', 'price': 30},
        {'name_ar': 'بان كيك نوتيلا كبير', 'category': 'حلويات', 'subcategory': 'البان كيك', 'price': 40},
        {'name_ar': 'بان كيك وايت صغير', 'category': 'حلويات', 'subcategory': 'البان كيك', 'price': 30},
        {'name_ar': 'بان كيك وايت كبير', 'category': 'حلويات', 'subcategory': 'البان كيك', 'price': 40},
        {'name_ar': 'بان كيك لوتس صغير', 'category': 'حلويات', 'subcategory': 'البان كيك', 'price': 35},
        {'name_ar': 'بان كيك لوتس كبير', 'category': 'حلويات', 'subcategory': 'البان كيك', 'price': 45},
        {'name_ar': 'بان كيك مكس صغير', 'category': 'حلويات', 'subcategory': 'البان كيك', 'price': 30},
        {'name_ar': 'بان كيك مكس وسط', 'category': 'حلويات', 'subcategory': 'البان كيك', 'price': 40},
        {'name_ar': 'بان كيك مكس كبير', 'category': 'حلويات', 'subcategory': 'البان كيك', 'price': 50},
        
        # ========== الوافل ==========
        {'name_ar': 'وافل نوتيلا', 'category': 'حلويات', 'subcategory': 'الوافل', 'price': 45},
        {'name_ar': 'وافل وايت', 'category': 'حلويات', 'subcategory': 'الوافل', 'price': 45},
        {'name_ar': 'وافل لوتس', 'category': 'حلويات', 'subcategory': 'الوافل', 'price': 50},
        {'name_ar': 'وافل هاف اند هاف', 'category': 'حلويات', 'subcategory': 'الوافل', 'price': 50},
        {'name_ar': 'وافل فورسيزون', 'category': 'حلويات', 'subcategory': 'الوافل', 'price': 55},
        {'name_ar': 'وافل القنصل', 'category': 'حلويات', 'subcategory': 'الوافل', 'price': 65},
        
        # ========== ام على ==========
        {'name_ar': 'ام على سادة', 'category': 'حلويات', 'subcategory': 'ام على', 'price': 40},
        {'name_ar': 'ام على مكسرات', 'category': 'حلويات', 'subcategory': 'ام على', 'price': 45},
        {'name_ar': 'ام على فواكه', 'category': 'حلويات', 'subcategory': 'ام على', 'price': 50},
        {'name_ar': 'ام على نوتيلا', 'category': 'حلويات', 'subcategory': 'ام على', 'price': 50},
        {'name_ar': 'ام على لوتس', 'category': 'حلويات', 'subcategory': 'ام على', 'price': 50},
        {'name_ar': 'طاجن نوتيلا', 'category': 'حلويات', 'subcategory': 'ام على', 'price': 45},
        {'name_ar': 'طاجن لوتس', 'category': 'حلويات', 'subcategory': 'ام على', 'price': 50},
        
        # ========== الكريب ==========
        {'name_ar': 'كريب بطاطس', 'category': 'أكل', 'subcategory': 'الكريب', 'price': 35},
        {'name_ar': 'كريب برجر', 'category': 'أكل', 'subcategory': 'الكريب', 'price': 70},
        {'name_ar': 'كريب سوسيس', 'category': 'أكل', 'subcategory': 'الكريب', 'price': 60},
        {'name_ar': 'كريب بالية', 'category': 'أكل', 'subcategory': 'الكريب', 'price': 60},
        {'name_ar': 'كريب استربس', 'category': 'أكل', 'subcategory': 'الكريب', 'price': 75},
        {'name_ar': 'كريب زنجر', 'category': 'أكل', 'subcategory': 'الكريب', 'price': 75},
        {'name_ar': 'كريب شاورما فراخ', 'category': 'أكل', 'subcategory': 'الكريب', 'price': 75},
        {'name_ar': 'كريب مكسيكانو فاير', 'category': 'أكل', 'subcategory': 'الكريب', 'price': 75},
        {'name_ar': 'كريب مكس فراخ', 'category': 'أكل', 'subcategory': 'الكريب', 'price': 75},
        {'name_ar': 'كريب مكس لحم', 'category': 'أكل', 'subcategory': 'الكريب', 'price': 75},
        {'name_ar': 'كريب دونر', 'category': 'أكل', 'subcategory': 'الكريب', 'price': 85},
        
        # ========== كريب مكسات ==========
        {'name_ar': 'سوبر القنصل', 'category': 'أكل', 'subcategory': 'كريب مكسات', 'price': 100},
        {'name_ar': 'F16', 'category': 'أكل', 'subcategory': 'كريب مكسات', 'price': 120, 'description': 'برجر - كرانشي - سجق - حلقات بصل'},
        {'name_ar': 'العتولة', 'category': 'أكل', 'subcategory': 'كريب مكسات', 'price': 100, 'description': 'فراخ جريل - سوسيس - مشروم'},
        {'name_ar': 'المدمرة ايلاات', 'category': 'أكل', 'subcategory': 'كريب مكسات', 'price': 115, 'description': 'فراخ كرانشي - شاورمه - بانية - استيك موزريلا'},
        {'name_ar': 'القنصل', 'category': 'أكل', 'subcategory': 'كريب مكسات', 'price': 120, 'description': 'برجر - سجق - دونر - سوسيس'},
        
        # ========== البيتزا ==========
        {'name_ar': 'بيتزا مرجريتا', 'category': 'أكل', 'subcategory': 'البيتزا', 'price': 80},
        {'name_ar': 'بيتزا سوسيس', 'category': 'أكل', 'subcategory': 'البيتزا', 'price': 90},
        {'name_ar': 'بيتزا برجر', 'category': 'أكل', 'subcategory': 'البيتزا', 'price': 120},
        {'name_ar': 'بيتزا لحم مفرومه', 'category': 'أكل', 'subcategory': 'البيتزا', 'price': 130},
        {'name_ar': 'بيتزا مكس لحم', 'category': 'أكل', 'subcategory': 'البيتزا', 'price': 150},
        {'name_ar': 'بيتزا مكس جبن', 'category': 'أكل', 'subcategory': 'البيتزا', 'price': 110},
        {'name_ar': 'بيتزا تشكن رانش', 'category': 'أكل', 'subcategory': 'البيتزا', 'price': 140},
        {'name_ar': 'بيتزا تشكن باربكيوا', 'category': 'أكل', 'subcategory': 'البيتزا', 'price': 140},
        {'name_ar': 'بيتزا شاورما فراخ', 'category': 'أكل', 'subcategory': 'البيتزا', 'price': 130},
        {'name_ar': 'بيتزا القنصل', 'category': 'أكل', 'subcategory': 'البيتزا', 'price': 170},
        
        # ========== الفراي ==========
        {'name_ar': 'بطاطس شيدر', 'category': 'أكل', 'subcategory': 'الفراي', 'price': 35},
        {'name_ar': 'بطاطس هالبينو', 'category': 'أكل', 'subcategory': 'الفراي', 'price': 40},
        {'name_ar': 'تشكن فرايز', 'category': 'أكل', 'subcategory': 'الفراي', 'price': 50},
        {'name_ar': 'فرايز مكس صوص', 'category': 'أكل', 'subcategory': 'الفراي', 'price': 45},
        {'name_ar': 'فرايز دونر', 'category': 'أكل', 'subcategory': 'الفراي', 'price': 50},
        
        # ========== الريزو ==========
        {'name_ar': 'ريزو زنجر', 'category': 'أكل', 'subcategory': 'الريزو', 'price': 55},
        {'name_ar': 'ريزو شاورما', 'category': 'أكل', 'subcategory': 'الريزو', 'price': 55},
        {'name_ar': 'ريزو مكسيكانو', 'category': 'أكل', 'subcategory': 'الريزو', 'price': 55},
        {'name_ar': 'ريزو ايلاات', 'category': 'أكل', 'subcategory': 'الريزو', 'price': 75},
        {'name_ar': 'ريزو سجق', 'category': 'أكل', 'subcategory': 'الريزو', 'price': 50},
        {'name_ar': 'ريزو سوسيس', 'category': 'أكل', 'subcategory': 'الريزو', 'price': 50},
        {'name_ar': 'ريزو دونر', 'category': 'أكل', 'subcategory': 'الريزو', 'price': 65},
        {'name_ar': 'ريزو دونر كرانشي', 'category': 'أكل', 'subcategory': 'الريزو', 'price': 75},
        
        # ========== الباستا ==========
        {'name_ar': 'باستا نجرسكو', 'category': 'أكل', 'subcategory': 'الباستا', 'price': 80},
        {'name_ar': 'باستا فرن', 'category': 'أكل', 'subcategory': 'الباستا', 'price': 70},
        {'name_ar': 'باستا ماك اند تشكن', 'category': 'أكل', 'subcategory': 'الباستا', 'price': 70},
        {'name_ar': 'باستا فاهيتا', 'category': 'أكل', 'subcategory': 'الباستا', 'price': 75},
        {'name_ar': 'باستا سجق', 'category': 'أكل', 'subcategory': 'الباستا', 'price': 65},
        
        # ========== الكالزوني ==========
        {'name_ar': 'كالزوني برجر', 'category': 'أكل', 'subcategory': 'الكالزوني', 'price': 70},
        {'name_ar': 'كالزوني سوسيس', 'category': 'أكل', 'subcategory': 'الكالزوني', 'price': 70},
        {'name_ar': 'كالزوني سوبر فراخ', 'category': 'أكل', 'subcategory': 'الكالزوني', 'price': 80},
        {'name_ar': 'كالزوني مكس لحم', 'category': 'أكل', 'subcategory': 'الكالزوني', 'price': 90},
        {'name_ar': 'كالزوني كرانشي', 'category': 'أكل', 'subcategory': 'الكالزوني', 'price': 75},
        {'name_ar': 'كالزوني القنصل', 'category': 'أكل', 'subcategory': 'الكالزوني', 'price': 95},
        {'name_ar': 'كالزوني شاورمه فراخ', 'category': 'أكل', 'subcategory': 'الكالزوني', 'price': 80},
        
        # ========== السندوتشات ==========
        {'name_ar': 'برجر كلاسيك دبل', 'category': 'أكل', 'subcategory': 'السندوتشات', 'price': 70},
        {'name_ar': 'برجر كلاسيك سنجل', 'category': 'أكل', 'subcategory': 'السندوتشات', 'price': 55},
        {'name_ar': 'برجر شيدر دبل', 'category': 'أكل', 'subcategory': 'السندوتشات', 'price': 85},
        {'name_ar': 'برجر شيدر سنجل', 'category': 'أكل', 'subcategory': 'السندوتشات', 'price': 70},
        {'name_ar': 'تشكن فلات دبل', 'category': 'أكل', 'subcategory': 'السندوتشات', 'price': 90},
        {'name_ar': 'تشكن فلات سنجل', 'category': 'أكل', 'subcategory': 'السندوتشات', 'price': 75},
        {'name_ar': 'تشكن رانش', 'category': 'أكل', 'subcategory': 'السندوتشات', 'price': 75},
        {'name_ar': 'وايت تشكن', 'category': 'أكل', 'subcategory': 'السندوتشات', 'price': 75},
        {'name_ar': 'تشكن فاير', 'category': 'أكل', 'subcategory': 'السندوتشات', 'price': 75},
        {'name_ar': 'تشكن بيج', 'category': 'أكل', 'subcategory': 'السندوتشات', 'price': 75},
        {'name_ar': 'تشكن بيج بوم', 'category': 'أكل', 'subcategory': 'السندوتشات', 'price': 85},
        
        # ========== السوري ==========
        {'name_ar': 'بطاطس موزريلا', 'category': 'أكل', 'subcategory': 'السوري', 'price': 35},
        {'name_ar': 'شاورما سوري', 'category': 'أكل', 'subcategory': 'السوري', 'price': 50},
        {'name_ar': 'زنجر سوري', 'category': 'أكل', 'subcategory': 'السوري', 'price': 45},
        {'name_ar': 'بطاطس رومي مدخن', 'category': 'أكل', 'subcategory': 'السوري', 'price': 35},
        {'name_ar': 'بطاطس لايت مدخن', 'category': 'أكل', 'subcategory': 'السوري', 'price': 35},
        {'name_ar': 'تشكن توستر', 'category': 'أكل', 'subcategory': 'السوري', 'price': 50},
        {'name_ar': 'جريلك توستر (تورتيلا)', 'category': 'أكل', 'subcategory': 'السوري', 'price': 50},
        
        # ========== الاضافات ==========
        {'name_ar': 'اضافة برجر', 'category': 'أكل', 'subcategory': 'الاضافات', 'price': 20},
        {'name_ar': 'اضافة سوسيس', 'category': 'أكل', 'subcategory': 'الاضافات', 'price': 10},
        {'name_ar': 'اضافة دونر', 'category': 'أكل', 'subcategory': 'الاضافات', 'price': 10},
        {'name_ar': 'اضافة سجق', 'category': 'أكل', 'subcategory': 'الاضافات', 'price': 10},
        {'name_ar': 'اضافة زيتون', 'category': 'أكل', 'subcategory': 'الاضافات', 'price': 10},
        {'name_ar': 'اضافة كودو', 'category': 'أكل', 'subcategory': 'الاضافات', 'price': 10},
        {'name_ar': 'اضافة بطاطس', 'category': 'أكل', 'subcategory': 'الاضافات', 'price': 15},
        {'name_ar': 'اضافة استربس', 'category': 'أكل', 'subcategory': 'الاضافات', 'price': 20},
        {'name_ar': 'اضافة رومي', 'category': 'أكل', 'subcategory': 'الاضافات', 'price': 20},
        {'name_ar': 'اضافة موزريلا', 'category': 'أكل', 'subcategory': 'الاضافات', 'price': 10},
    ]
    
    for product in products:
        cursor.execute('''
            INSERT INTO products (name_ar, name_en, category, subcategory, price, description, available)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (product['name_ar'], product.get('name_en'), product['category'], 
              product.get('subcategory'), product['price'], 
              product.get('description'), 1))
    
    conn.commit()
    conn.close()
    print(f'تم إضافة {len(products)} منتج بنجاح!')

if __name__ == '__main__':
    init_products()

