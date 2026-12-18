"""To‘yxona va tadbirlar zali: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'event-venue',
 'title': 'To‘yxona va tadbirlar zali',
 'category': 'To‘y, yubiley va korporativ kechalar',
 'color': '#6d1a2b',
 'hero': 'Mehmonlaringiz sonini ayting, zalni shunga tayyorlaymiz',
 'description': '400 kishilik katta zal, 120 kishilik kichik zal va yozgi hovli. Oshxona, bezak, sahna va ovoz bir joyda.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Har kuni, 10:00–20:00 (ko‘rish uchun)',
 'fonts': 'family=Cinzel:wght@500;700&family=Hanken+Grotesk:wght@400;500;600',
 'payments': True,
 'has_script': True,
 'labels': {'catalog': 'Zallar va xizmatlar',
            'cta': 'Sanani band qilish',
            'item': 'So‘rash',
            'contact': 'Sanani band qilish',
            'contact_text': 'Tadbir turi, sana va mehmonlar sonini yozing. Menejer bo‘sh sanalarni tekshirib, ko‘rishga taklif qiladi.',
            'catalog_text': 'Narxlar bir kishi uchun yoki tadbir uchun. Menyu tatimidan keyin yakuniy hisob.',
            'details': 'Tadbir',
            'submit': 'Yuborish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Zalni o‘z ko‘zingiz bilan ko‘ring',
            'visit_text': 'Ko‘rish va menyu tatimi oldindan kelishiladi.',
            'search': 'Zal yoki xizmat...',
            'note': ''},
 'items': [('Katta zal', '400 kishigacha, sahna va raqs maydoni.', '250 000 so‘m / kishi', 'Zallar', '150–400 kishi'),
           ('Kichik zal', 'Yubiley va nikoh oqshomi uchun.', '220 000 so‘m / kishi', 'Zallar', '40–120 kishi'),
           ('Yozgi hovli', 'Ochiq havoda, favvora yonida.', '230 000 so‘m / kishi', 'Zallar', '50–200 kishi'),
           ('Bezak', 'Gul kompozitsiyalari, yorug‘lik, sahna.', '8 000 000 so‘mdan', 'Xizmatlar', 'tadbir uchun'),
           ('Ovoz va yorug‘lik', 'Ovoz uskunasi, ekran, operator.', '3 000 000 so‘m', 'Xizmatlar', 'tadbir uchun')],
 'faq': [('Sanani qancha oldin band qilish kerak?', 'To‘y mavsumi (avgust–oktabr) uchun 3–6 oy oldin. Boshqa paytlarda bir oy yetarli.'),
         ('Oldindan to‘lov qancha?', 'Sanani band qilish uchun 20%. Qolgani tadbirdan bir hafta oldin.'),
         ('O‘z taomimizni olib kelsak bo‘ladimi?', 'Asosiy menyu oshxonamizdan. Tort va mevalarni o‘zingiz olib kelishingiz mumkin.')]}
