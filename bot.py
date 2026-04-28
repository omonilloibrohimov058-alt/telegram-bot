"""
C++ OYD Fani - Telegram Test Boti
Ishga tushirish: python oyd_bot.py
"""

import logging
import random
import json
import os
from datetime import datetime
from telegram import Update, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import (
    Application, CommandHandler, MessageHandler,
    filters, ContextTypes, ConversationHandler
)

# ==================== SOZLAMALAR ====================
BOT_TOKEN = "8504391693:AAGNKjFXD1ED-bijgq0lvbEYe-vlX49NGf0"
ADMIN_ID = 8002872291          # Natijalar shunga keladi
STATS_FILE = "statistics.json" # Natijalar saqlanadigan fayl

# ==================== HOLATLAR ====================
NAME, QUIZ = range(2)

# ==================== SAVOLLAR ====================
ALL_QUESTIONS = [
    # BOB 1
    {"id":1,"chapter":1,"text":"Dasturlash paradigmasi tushunchasiga eng to'g'ri ta'rif?",
     "options":["Faqat OOP uslubi","Dastur yozish uchun ma'lum yondashuv va fikrlash tarzi","Faqat kompilyator bilan bog'liq","Dasturlash tillarining texnik spetsifikatsiyasi"],"correct":1},
    {"id":2,"chapter":1,"text":"1960-1970 yillarda qaysi dasturlash paradigmasi ommalashgan?",
     "options":["OOP","Funksional","Protsedurali","Mantiqiy"],"correct":2},
    {"id":3,"chapter":1,"text":"OOP paradigmasi qaysi davrda shakllana boshlagan?",
     "options":["1950-1960","1970-1980","1990-2000","2000-2010"],"correct":1},
    {"id":4,"chapter":1,"text":"Zamonaviy OOP tillariga qaysi biri kiradi?",
     "options":["FORTRAN","COBOL","C++","Assembly"],"correct":2},

    # BOB 2
    {"id":5,"chapter":2,"text":"Chiziqli dasturlarning asosiy ishlash tamoyili?",
     "options":["Parallel bajariladi","Yuqoridan pastga ketma-ket bajariladi","Faqat tsikllar orqali","Ob'ektlar orqali"],"correct":1},
    {"id":6,"chapter":2,"text":"Protsedurali dasturlashda asosiy e'tibor nimaga?",
     "options":["Ma'lumotlar yashirilishiga","Ob'ektlar aloqasiga","Funksiyalar va protseduralar ketma-ketligiga","Sinflar ierarxiyasiga"],"correct":2},
    {"id":7,"chapter":2,"text":"Protsedurali dasturlashning katta loyihalar uchun kamchiligi?",
     "options":["Funksiyalar mavjudligi","Global o'zgaruvchilar ko'p — kod murakkablashadi","Tsikllar ishlatilishi","Shartli operatorlar"],"correct":1},
    {"id":8,"chapter":2,"text":"Global o'zgaruvchilar muammosi nima?",
     "options":["Tezlikni oshiradi","Xotira tejaydi","Istalgan joyda o'zgartiriladi — xatolarni kuzatish qiyin","Kodni qisqartiradi"],"correct":2},

    # BOB 3
    {"id":9,"chapter":3,"text":"OOP da ob'ekt tushunchasiga qanday g'oya asos?",
     "options":["Matematik formulalar","Haqiqiy dunyo predmetlari va xususiyatlari","Faqat hisoblashlar","Kompyuter tuzilishi"],"correct":1},
    {"id":10,"chapter":3,"text":"Ob'yektning atributlari (xususiyatlari) deb nimaga aytiladi?",
     "options":["Funksiyalari","Ma'lumotlari (o'zgaruvchilari)","Klassiga","Merosxo'rlariga"],"correct":1},
    {"id":11,"chapter":3,"text":"MS Word ni chiziqli usulda yozib bo'lmaydi, chunki:",
     "options":["U juda kichik","U faqat Linux uchun","U juda murakkab va o'zaro bog'liq ob'ektlardan iborat","U faqat Java da yoziladi"],"correct":2},
    {"id":12,"chapter":3,"text":"Ob'yektning metodlari deganda nima?",
     "options":["Ma'lumotlari","Sinfi","Ob'ekt bajarishi mumkin bo'lgan amalar (funksiyalar)","Konstruktori"],"correct":2},

    # BOB 4
    {"id":13,"chapter":4,"text":"OOP da Sinf (Class) ning asosiy vazifasi?",
     "options":["Faqat ma'lumot saqlash","Ob'yektlar uchun shablon (qolip) bo'lish","Faqat funksiyalar to'plami","Xotirani boshqarish"],"correct":1},
    {"id":14,"chapter":4,"text":"C++ da sinf yaratishda qaysi kalit so'z ishlatiladi?",
     "options":["struct","object","class","type"],"correct":2},
    {"id":15,"chapter":4,"text":"Sinf ichidagi public: modifikatorining vazifasi?",
     "options":["A'zolarni yashirish","A'zolarga sinfdan tashqarida ham murojaat imkoni","Faqat konstruktor uchun","Meros olishni taqiqlash"],"correct":1},
    {"id":16,"chapter":4,"text":"Sinf va ob'yekt o'rtasidagi bog'liqlik?",
     "options":["Ular bir xil","Sinf — shablon, ob'yekt — shu shablondan yaratilgan narsa","Ob'yekt — shablon, sinf — real narsa","Bog'liq emas"],"correct":1},
    {"id":17,"chapter":4,"text":"C++ da sinf nomini yozish bo'yicha kelishuv?",
     "options":["Kichik harfdan","Raqamdan","Bosh (katta) harfdan","Pastki chiziqdan"],"correct":2},
    {"id":18,"chapter":4,"text":"C++ da sinf tanasining oxirida qaysi belgi shart?",
     "options":[".",":",";","!"],"correct":2},
    {"id":19,"chapter":4,"text":"Sinf va Struktura (struct) asosiy farqi?",
     "options":["Strukturada metodlar yo'q","Sinfda default kirish private, strukturada public","Ular bir xil","Strukturada konstruktor yo'q"],"correct":1},
    {"id":20,"chapter":4,"text":"Metodni sinf tashqarisida yozishda qaysi operator kerak?",
     "options":[".","->","::","::>"],"correct":2},

    # BOB 5
    {"id":21,"chapter":5,"text":"Konstruktorga eng to'g'ri ta'rif?",
     "options":["Ob'ektni o'chiruvchi metod","Ob'ekt yaratilganda avtomatik chaqiriladigan va uni ishga tushiruvchi metod","Ma'lumot qaytaruvchi metod","Meros olish uchun metod"],"correct":1},
    {"id":22,"chapter":5,"text":"Konstruktorning boshqa metodlardan farqi?",
     "options":["U faqat int qaytaradi","Sinf nomi bilan bir xil va qaytarish turi yo'q","Faqat private bo'ladi","Bir marta yoziladi"],"correct":1},
    {"id":23,"chapter":5,"text":"Default constructor deb qanday konstruktorga aytiladi?",
     "options":["Parametr qabul qilmaydigan","Faqat int parametrli","Nusxa oluvchi","Virtual"],"correct":0},
    {"id":24,"chapter":5,"text":"Copy constructor qachon ishga tushadi?",
     "options":["Ob'ekt o'chirilganda","Mavjud ob'ektdan yangi ob'ekt nusxalanayotganda","Sinf e'lon qilinganda","Metod chaqirilganda"],"correct":1},
    {"id":25,"chapter":5,"text":"Destruktor nima va qachon chaqiriladi?",
     "options":["Yangi ob'ekt yaratiladigan metod","Ob'ekt xotiradan o'chirilayotganda avtomatik chaqiriladigan metod","Faqat manuall chaqiriladigan","Meros olish uchun"],"correct":1},
    {"id":26,"chapter":5,"text":"C++ da destruktor sintaksisi?",
     "options":["destructor ClassName() {}","~ClassName() {}","delete ClassName() {}","void destroy() {}"],"correct":1},
    {"id":27,"chapter":5,"text":"Konstruktor va destruktor ishlash tartibi?",
     "options":["Destruktor birinchi","Bir vaqtda","Konstruktor birinchi, destruktor oxirida","Tartib ahamiyatsiz"],"correct":2},
    {"id":28,"chapter":5,"text":"Parametrli konstruktorning afzalligi?",
     "options":["Tezroq ishlaydi","Ob'ektni yaratishda boshlang'ich qiymatlarni uzatish imkoni","Kam xotira oladi","Meros olishda ishlatiladi"],"correct":1},

    # BOB 6
    {"id":29,"chapter":6,"text":"Inkapsulyatsiyaning asosiy maqsadi?",
     "options":["Kodni qisqartirish","Ma'lumotlarni yashirish va belgilangan metodlar orqali kirish","Dasturni tezlashtirish","Meros olishni osonlashtirish"],"correct":1},
    {"id":30,"chapter":6,"text":"private modifikatori ostidagi ma'lumotlarga qayerda murojaat?",
     "options":["Istalgan joyda","Faqat voris sinflarda","Faqat shu sinf ichidagi metodlarda","Hech qayerda"],"correct":2},
    {"id":31,"chapter":6,"text":"Getter metodlarining vazifasi?",
     "options":["Ma'lumotni o'zgartirish","Private atributning qiymatini o'qib berish","Ob'ektni o'chirish","Yangi ob'ekt yaratish"],"correct":1},
    {"id":32,"chapter":6,"text":"Setter metodlari nima uchun?",
     "options":["Ma'lumotni o'qish","Private atributga tekshiruvlar bilan yangi qiymat berish","Ob'ektni nusxalash","Meros olish"],"correct":1},
    {"id":33,"chapter":6,"text":"Nima uchun atributlarni public qilish tavsiya etilmaydi?",
     "options":["Ko'proq xotira oladi","Istalgan joydan nazoratisiz o'zgartiriladi — xatolarga olib keladi","Sekinroq ishlaydi","C++ da qonuniy emas"],"correct":1},
    {"id":34,"chapter":6,"text":"Getter metodida const kalit so'zi nimani bildiradi?",
     "options":["Metod int qaytaradi","Metod ob'ektni o'zgartirmaydi (faqat o'qiydi)","Metod private bo'ladi","Metod virtual bo'ladi"],"correct":1},

    # BOB 7
    {"id":35,"chapter":7,"text":"Sinfning yashirin qismi (Implementation details) deganda?",
     "options":["Sinf nomi","Ichki implementatsiya — private ma'lumotlar va ularni qayta ishlash","Public metodlar","Konstruktor"],"correct":1},
    {"id":36,"chapter":7,"text":"C++ da kirish modifikatorlari nechta?",
     "options":["2 ta (public, private)","3 ta (public, private, protected)","4 ta","1 ta"],"correct":1},
    {"id":37,"chapter":7,"text":"Getter/Setter qaysi OOP tamoyilining amaliy ifodasi?",
     "options":["Polimorfizm","Meros olish","Inkapsulyatsiya","Abstraksiya"],"correct":2},

    # BOB 8
    {"id":38,"chapter":8,"text":"Meros olish tamoyilining asosiy mohiyati?",
     "options":["Ob'ektlarni o'chirish","Mavjud sinf asosida yangi sinf yaratish va xususiyatlarini meros olish","Faqat konstruktorlarni meros olish","Xotira tejash"],"correct":1},
    {"id":39,"chapter":8,"text":"C++ da meros olish sintaksisi?",
     "options":["class D implements B {}","class D : public B {}","class D extends B {}","class D(B) {}"],"correct":1},
    {"id":40,"chapter":8,"text":"protected ning private dan farqi?",
     "options":["Sekinroq ishlaydi","Voris sinflarda ham murojaat mumkin","Faqat konstruktorda","Farqi yo'q"],"correct":1},
    {"id":41,"chapter":8,"text":"Bola klass ob'ekti yaratilganda konstruktorlar tartibi?",
     "options":["Avval bola, keyin ota","Faqat bola","Avval ota, keyin bola","Bir vaqtda"],"correct":2},
    {"id":42,"chapter":8,"text":"Destruktorlar meros ierarxiyasida tartibi?",
     "options":["Avval ota, keyin bola","Faqat bola","Avval bola, keyin ota","Belgilanmagan"],"correct":2},
    {"id":43,"chapter":8,"text":"'is-a' munosabati qanday ifodalanadi?",
     "options":["It Hayvon emas","It — Hayvon, ya'ni It sinfi Hayvon sinfidan meros oladi","Faqat abstrakt sinflarda","Polimorfizm bilan bog'liq"],"correct":1},

    # BOB 9
    {"id":44,"chapter":9,"text":"Polimorfizm OOP da nima vazifani bajaradi?",
     "options":["Ko'p shakllik — bir interfeys orqali turli ob'ektlarga murojaat","Meros olish jarayoni","Ma'lumotlarni yashirish","Sinf yaratish"],"correct":0},
    {"id":45,"chapter":9,"text":"virtual kalit so'zi nima uchun?",
     "options":["Virtual xotiraga joylashtirish","Dinamik bog'lanish (runtime polymorphism) uchun","Funksiyani tezlashtirish","Meros olishni taqiqlash"],"correct":1},
    {"id":46,"chapter":9,"text":"Sof virtual funksiya sintaksisi?",
     "options":["virtual void f() override;","virtual void f() = 0;","pure virtual void f();","abstract void f();"],"correct":1},
    {"id":47,"chapter":9,"text":"Abstrakt sinf deb qanday sinfga aytiladi?",
     "options":["Metodi yo'q sinf","Kamida bitta sof virtual funksiyali sinf","Faqat private a'zoli sinf","Meros olmaydigan sinf"],"correct":1},
    {"id":48,"chapter":9,"text":"Virtual destruktor nima uchun muhim?",
     "options":["Tezlikni oshirish","Bola klass ota ko'rsatkichi orqali o'chirilganda to'g'ri destruktor chaqirilishi","Xotira tejash","Meros olishni osonlashtirish"],"correct":1},
    {"id":49,"chapter":9,"text":"Dinamik bog'lanish (Late Binding) qachon sodir bo'ladi?",
     "options":["Kompilyatsiya vaqtida","Dastur yuklanayotganda","Dastur bajarilishi vaqtida virtual funksiyalar orqali","Sinf e'lon qilinganda"],"correct":2},

    # BOB 10
    {"id":50,"chapter":10,"text":"Ko'rsatkich (Pointer) tushunchasi?",
     "options":["Oddiy o'zgaruvchi","Boshqa o'zgaruvchining xotiradagi manzilini saqlaydigan o'zgaruvchi","Massiv elementi","Funksiya parametri"],"correct":1},
    {"id":51,"chapter":10,"text":"O'zgaruvchi manzilini olish operatori?",
     "options":["*","&","->","::"],"correct":1},
    {"id":52,"chapter":10,"text":"Dereferencing amali nima?",
     "options":["Manzilni olish","Ko'rsatkich orqali u saqlagan manzildagi qiymatga murojaat","Ko'rsatkichni o'chirish","Yangi ko'rsatkich yaratish"],"correct":1},
    {"id":53,"chapter":10,"text":"new operatorining vazifasi?",
     "options":["O'zgaruvchini o'chirish","Heap xotirasida joy ajratish va ko'rsatkich qaytarish","Stack xotirasida joy ajratish","O'zgaruvchini nusxalash"],"correct":1},
    {"id":54,"chapter":10,"text":"Memory Leak qachon yuzaga keladi?",
     "options":["Ko'p o'zgaruvchi yaratilganda","new bilan ajratilgan xotira delete bilan ozod qilinmaganda","Ko'p funksiya chaqirilganda","Tsikldan foydalanilganda"],"correct":1},

    # BOB 11
    {"id":55,"chapter":11,"text":"Funksiyalarni qayta yuklash (overloading) nima?",
     "options":["Funksiyani o'chirish va qayta yozish","Bir xil nomda, turli parametrli funksiyalar yaratish","Funksiyani meros olish","Virtual funksiya yaratish"],"correct":1},
    {"id":56,"chapter":11,"text":"Kompilyator qaysi funksiyani aniqlaydi?",
     "options":["Nom bo'yicha","Qaytarish turi bo'yicha","Argumentlar turi va soni bo'yicha","Tartib raqami bo'yicha"],"correct":2},
    {"id":57,"chapter":11,"text":"Funksiyalarni qayta yuklash afzalligi?",
     "options":["Tezlashtiradi","Bir mantiqiy amalni turli turlar uchun yagona nom ostida bajarish","Xotira tejaydi","Kompilyatsiyani tezlashtiradi"],"correct":1},
    {"id":58,"chapter":11,"text":"Funksiya imzosi (signature) deganda nima?",
     "options":["Faqat nom","Nom va parametrlar ro'yxati (turi, soni, tartibi)","Faqat qaytarish turi","Funksiya tanasi"],"correct":1},
    {"id":59,"chapter":11,"text":"Qayta yuklash polimorfizmning qaysi turiga kiradi?",
     "options":["Dinamik (Runtime)","Statik (Compile-time)","Virtual","Meros"],"correct":1},

    # BOB 12
    {"id":60,"chapter":12,"text":"Operatorlarni qayta yuklash nima uchun?",
     "options":["Operatorlarni o'chirish","Sinf ob'ektlari uchun standart operatorlarni ishlatish mumkin bo'lsin deb","Tezlikni oshirish","Meros olish"],"correct":1},
    {"id":61,"chapter":12,"text":"Operatorni qayta yuklashda kalit so'z?",
     "options":["overload","operator","virtual","override"],"correct":1},
    {"id":62,"chapter":12,"text":"Qaysi operatorni qayta yuklash TAQIQLANGAN?",
     "options":["+","-","::","[]"],"correct":2},
    {"id":63,"chapter":12,"text":"Operatorlar ustunlik darajasi (precedence) o'zgaradimi?",
     "options":["Ha, ixtiyoriy","Yo'q, o'zgarmaydi","Faqat unar uchun","Faqat binar uchun"],"correct":1},

    # BOB 13
    {"id":64,"chapter":13,"text":"Sinf shablonlarining asosiy vazifasi?",
     "options":["Faqat int bilan ishlash","Turli turlar uchun qayta ishlatiladigan umumiy sinf yaratish","Virtual funksiyalar yaratish","Meros olishni soddalashtirish"],"correct":1},
    {"id":65,"chapter":13,"text":"Sinf shablonini e'lon qilish sintaksisi?",
     "options":["generic <type T>","template <typename T>","class<T>","type<T>"],"correct":1},
    {"id":66,"chapter":13,"text":"T harfi shablonda nimani anglatadi?",
     "options":["Faqat int turini","Sinf nomini","Tur parametri — har qanday tur o'rniga ishlatiluvchi placeholder","Template nomini"],"correct":2},
    {"id":67,"chapter":13,"text":"Shablon asosida ob'ekt yaratish?",
     "options":["MyClass obj;","MyClass<int> obj;","MyClass(int) obj;","template MyClass obj;"],"correct":1},
    {"id":68,"chapter":13,"text":"Sinf shablonlaridan foydalanish afzalligi?",
     "options":["Tezlashtiradi","Kod qayta ishlatilishini ta'minlaydi — bir sinf turli turlar uchun","Xotira tejaydi","Kompilyatsiyani soddalashtiradi"],"correct":1},

    # BOB 14 (Kod testlari)
    {"id":70,"chapter":14,"text":"Kod natijasi:\nclass Bino { public:\n  Bino(){cout<<\"B\";} ~Bino(){cout<<\"D\";} };\nint main(){ Bino *b=new Bino(); delete b; }",
     "options":["BD","DB","B","D"],"correct":0},
    {"id":71,"chapter":14,"text":"MyClass(MyClass obj) nusxa konstruktori xato, chunki:",
     "options":["Nomi noto'g'ri","Parametr reference bo'lishi kerak: MyClass(const MyClass& obj)","public emas","Qaytarish turi yo'q"],"correct":1},
    {"id":72,"chapter":14,"text":"static int n=0, 3 ta Counter ob'ekti yaratilsa, show() nima chiqaradi?",
     "options":["0","1","3","Xatolik"],"correct":2},
    {"id":73,"chapter":14,"text":"Box(int w){} parametrli konstruktor bor, Box b1; yozilsa xato bormi?",
     "options":["Xato yo'q","Ha — parametrsiz yaratilmoqda, default konstruktor yo'q","Sinf nomi xato","main xato"],"correct":1},
    {"id":74,"chapter":14,"text":"virtual bo'lmagan show(), Base *p=new Derived(); p->show(); nima?",
     "options":["D (Derived)","B (Base — statik bog'lanish)","BD","Xatolik"],"correct":1},
    {"id":75,"chapter":14,"text":"Sof virtual funksiya (=0) yozilganda nima bo'ladi?",
     "options":["Sinf o'chadi","Sinf abstrakt bo'ladi — ob'ekt olib bo'lmaydi","Funksiya o'chadi","Hech narsa"],"correct":1},
]

# ==================== SAVOL TANLASH ====================
def pick_questions():
    chapters = {}
    for q in ALL_QUESTIONS:
        ch = q["chapter"]
        chapters.setdefault(ch, []).append(q)

    selected = []
    # 1-13 bobdan bittadan
    for ch in range(1, 14):
        if ch in chapters:
            selected.append(random.choice(chapters[ch]))

    # 14-bobdan 2 ta
    if 14 in chapters:
        extras = random.sample(chapters[14], min(2, len(chapters[14])))
        selected.extend(extras)

    random.shuffle(selected)
    return selected[:15]

# ==================== STATISTIKA ====================
def load_stats():
    if os.path.exists(STATS_FILE):
        with open(STATS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_stats(data):
    with open(STATS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def add_result(name, score, total):
    stats = load_stats()
    stats.append({
        "name": name,
        "score": score,
        "total": total,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M")
    })
    save_stats(stats)

# ==================== BOT HANDLERLARI ====================
logging.basicConfig(level=logging.INFO)

LABELS = ["🅰", "🅱", "🅲", "🅳"]
LETTER = ["a", "b", "c", "d"]

async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    ctx.user_data.clear()
    await update.message.reply_text(
        "👋 Salom! Bu C++ OYD fani oraliq nazorat botidir.\n\n"
        "📝 Test 15 ta savoldan iborat.\n"
        "⏱ Har bir savolga a, b, c yoki d deb javob bering.\n\n"
        "Boshlash uchun ism va familiyangizni yozing:\n"
        "(Masalan: Alisher Navoiy)",
        reply_markup=ReplyKeyboardRemove()
    )
    return NAME

async def get_name(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    name = update.message.text.strip()
    if len(name) < 3:
        await update.message.reply_text("❗ Iltimos, to'liq ism familiya kiriting.")
        return NAME

    ctx.user_data["name"] = name
    ctx.user_data["questions"] = pick_questions()
    ctx.user_data["current"] = 0
    ctx.user_data["score"] = 0
    ctx.user_data["answers"] = []

    await update.message.reply_text(
        f"✅ Rahmat, {name}!\n\nTest boshlanmoqda... Omad! 🍀",
        reply_markup=ReplyKeyboardRemove()
    )
    await send_question(update, ctx)
    return QUIZ

async def send_question(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    idx = ctx.user_data["current"]
    questions = ctx.user_data["questions"]
    q = questions[idx]

    # Variantlarni aralashtirish
    order = [0, 1, 2, 3]
    random.shuffle(order)
    ctx.user_data["order"] = order

    # Keyboard
    keyboard = [[f"{LETTER[i]}) {q['options'][order[i]]}"] for i in range(4)]
    markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)

    text = (
        f"📌 Savol {idx+1}/15\n\n"
        f"❓ {q['text']}\n\n"
        + "\n".join([f"{LETTER[i]}) {q['options'][order[i]]}" for i in range(4)])
    )

    await update.message.reply_text(text, reply_markup=markup)

async def handle_answer(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    user_input = update.message.text.strip().lower()

    # Faqat harf qabul qilish (a/b/c/d yoki tugma matni)
    letter = None
    for l in LETTER:
        if user_input.startswith(l):
            letter = l
            break

    if letter is None:
        await update.message.reply_text("❗ Faqat a, b, c yoki d tugmasini bosing!")
        return QUIZ

    idx = ctx.user_data["current"]
    questions = ctx.user_data["questions"]
    q = questions[idx]
    order = ctx.user_data["order"]

    chosen_pos = LETTER.index(letter)       # Foydalanuvchi tanlagan pozitsiya (0-3)
    chosen_original = order[chosen_pos]     # Asl savoldagi indeks
    correct_original = q["correct"]         # To'g'ri javobning asl indeksi

    # To'g'ri javob qaysi harfda ekanligini topish
    correct_pos = order.index(correct_original)
    correct_letter = LETTER[correct_pos]

    is_correct = (chosen_original == correct_original)
    if is_correct:
        ctx.user_data["score"] += 1
        feedback = "✅ To'g'ri!"
    else:
        feedback = f"❌ Noto'g'ri. To'g'ri javob: {correct_letter}) {q['options'][correct_original]}"

    ctx.user_data["current"] += 1
    ctx.user_data["answers"].append(is_correct)

    await update.message.reply_text(feedback, reply_markup=ReplyKeyboardRemove())

    if ctx.user_data["current"] < 15:
        await send_question(update, ctx)
        return QUIZ
    else:
        await finish_quiz(update, ctx)
        return ConversationHandler.END

async def finish_quiz(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    name = ctx.user_data["name"]
    score = ctx.user_data["score"]
    total = 15
    pct = round(score / total * 100)

    if score >= 13:   grade = "A'lo (5) ⭐⭐⭐"
    elif score >= 10: grade = "Yaxshi (4) ⭐⭐"
    elif score >= 7:  grade = "Qoniqarli (3) ⭐"
    else:             grade = "Qoniqarsiz (2) ❌"

    result_text = (
        f"🏁 Test yakunlandi!\n\n"
        f"👤 Talaba: {name}\n"
        f"✅ To'g'ri: {score}/{total} ({pct}%)\n"
        f"📊 Baho: {grade}\n"
        f"🕐 Sana: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
        f"Qayta urinish uchun /start bosing."
    )

    await update.message.reply_text(result_text, reply_markup=ReplyKeyboardRemove())

    # Statistikaga saqlash
    add_result(name, score, total)

    # Adminga xabar yuborish
    try:
        admin_msg = (
            f"📬 Yangi natija!\n\n"
            f"👤 {name}\n"
            f"✅ {score}/{total} ({pct}%)\n"
            f"📊 {grade}\n"
            f"🕐 {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        )
        await ctx.bot.send_message(chat_id=ADMIN_ID, text=admin_msg)
    except Exception as e:
        logging.warning(f"Admin xabar yuborishda xato: {e}")

async def stats_command(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("❌ Bu buyruq faqat admin uchun.")
        return

    stats = load_stats()
    if not stats:
        await update.message.reply_text("📭 Hali hech kim test topshirmagan.")
        return

    lines = ["📊 *Statistika*\n"]
    total_sum = 0
    for i, r in enumerate(stats, 1):
        pct = round(r["score"] / r["total"] * 100)
        lines.append(f"{i}. {r['name']} — {r['score']}/{r['total']} ({pct}%) | {r['time']}")
        total_sum += pct

    avg = round(total_sum / len(stats))
    lines.append(f"\n👥 Jami: {len(stats)} kishi")
    lines.append(f"📈 O'rtacha: {avg}%")

    await update.message.reply_text("\n".join(lines), parse_mode="Markdown")

async def cancel(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("❌ Test bekor qilindi. /start bilan qayta boshlang.", reply_markup=ReplyKeyboardRemove())
    return ConversationHandler.END

# ==================== ISHGA TUSHIRISH ====================
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_name)],
            QUIZ: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_answer)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )

    app.add_handler(conv)
    app.add_handler(CommandHandler("statistika", stats_command))

    print("✅ Bot ishga tushdi! Telegramda /start bosing.")
    print("📊 Statistika: /statistika buyrug'i (faqat admin)")
    print("❌ To'xtatish: Ctrl+C")
    app.run_polling()

if __name__ == "__main__":
    main()