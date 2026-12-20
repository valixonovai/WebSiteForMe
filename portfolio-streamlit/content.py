"""Portfolio matnlari, manzillar va sanalar shu yerda tahrirlanadi."""

NAME = "Ilyosbek Valixonov"
INTRO = (
    "Najot Ta’limda ma’lumotlar tahlilidan dars beraman. "
    "SignBridge jamoasiga rahbarlik qilaman."
)
EMAIL = "talaba4077@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/ilyosbek-valikhanov-1666472b1"
SOCIALS = [
    ("GitHub", "github.svg", "https://github.com/valixonovai"),
    ("LinkedIn", "linkedin.svg", LINKEDIN),
    ("Telegram", "telegram.svg", "https://t.me/valixonovai"),
    ("Elektron pochta", "mail.svg", f"mailto:{EMAIL}"),
]

# Har bir bo‘limda eng yangi yozuvni boshiga qo‘shing.
EDUCATION = [
    {
        "date": "2026",
        "name": "Mohirdev",
        "url": "https://mohirdev.uz/kasblar/data-science-va-suniy-intellekt/",
        "icon": "mohir.svg",
        "direction": "Data Science va sun’iy intellekt kursi",
        "technologies": [
            "Python", "Git", "NumPy", "pandas", "Matplotlib", "Seaborn",
            "scikit-learn", "PyTorch", "TensorFlow", "ETL/ELT",
        ],
    },
    {
        "date": "2025",
        "name": "School 21",
        "url": "https://school21.uz/",
        "icon": "school.png",
        "direction": "Dasturlash asoslari (bir oylik intensiv kurs)",
        "technologies": ["C", "C++", "Git", "Linux"],
    },
    {
        "date": "2022–2026",
        "name": "Farg‘ona davlat texnika universiteti",
        "url": "https://fstu.uz/",
        "icon": "talim.svg",
        "direction": "Kompyuter injiniringi fakulteti, «Sun’iy intellekt» yo‘nalishi",
        "topics": ["Matematika", "Robototexnika", "Dasturlash", "Sun’iy intellekt", "Mantiq"],
    },
    {
        "date": "2022",
        "name": "IT Park",
        "url": "https://it-park.uz/uz/itpark",
        "icon": "web.svg",
        "direction": "Veb-dasturlash",
        "technologies": ["HTML", "CSS", "Bootstrap", "JavaScript"],
    },
    {
        "date": "2020–2022",
        "name": "Kollej",
        "icon": "car.svg",
        "direction": "Avtomobillarga texnik xizmat ko‘rsatish",
    },
]

EXPERIENCE = [
    {
        "date": "2026",
        "name": "Najot Ta’lim",
        "url": "https://najottalim.uz/",
        "icon": "najot.png",
        "direction": "Data analitika o‘qituvchisi",
        "technologies": ["Excel", "SQL", "Python", "pandas", "Power BI", "Statistika"],
    },
    {
        "date": "2024–2026",
        "name": "Universitetning sun’iy intellekt laboratoriyasi",
        "url": "https://fstu.uz/",
        "icon": "ai.svg",
        "direction": "Kompyuter ko‘rishi va mashinaviy o‘rganish bo‘yicha amaliyotchi",
    },
    {
        "date": "2024",
        "name": "RCS AI Lab",
        "icon": "tahlil.svg",
        "direction": "Data Science stajyori — ma’lumotlarni tahlil qilish",
    },
]

ACHIEVEMENTS = [
    {
        "date": "2025",
        "name": "Muhandislik.uz",
        "url": "https://fstu.uz/event/750",
        "icon": "award.svg",
        "direction": "Respublika tanlovining «Eng yaxshi g‘oya» yo‘nalishida 1-o‘rin",
    },
]

# Keyingi loyihalar uchun quyidagi yozuvni namuna sifatida ishlating.
PROJECTS = [
    {
        "name": "SignBridge",
        "period": "2025-yildan hozirgacha",
        "image": "signbridge.png",
        "url": "https://play.google.com/store/apps/details?id=uz.translator.ishora_tech",
        "link_text": "Google Play’da ochish",
        "description": (
            "O‘zbek imo-ishora tilini o‘rganish uchun mobil ilova. "
            "Unda video lug‘at, darslar va testlar bor."
        ),
        "role": (
            "Ilovani ishlab chiqaman. Imo-ishoralar bo‘yicha ma’lumot to‘playman "
            "va ularni taniydigan sun’iy intellekt modellari ustida ishlayman."
        ),
    },
]

SKILLS = {
    "Ma’lumotlar tahlili": ["Excel", "SQL", "Power BI", "Python", "pandas", "NumPy"],
    "Sun’iy intellekt": [
        "Mashinaviy o‘rganish", "chuqur o‘rganish", "tabiiy tilni qayta ishlash (NLP)", "TensorFlow",
    ],
    "Boshqa yo‘nalishlar": [
        "Data Science", "ma’lumotlarni boshqarish", "Android ilovalarini yaratish", "kiberxavfsizlik",
    ],
}

# Har bir sertifikat uchun sana, nom, tashkilot va asl manzil.
CERTIFICATES = [
    (
        "2026-yil 4-sentabr", "Data Science va Sun’iy Intellekt", "Mohirdev",
        "https://assets.mohirdev.uz/users/64d8e0842b543f08b7fcc4a7/certificates/"
        "cert-42755d57-13d2-483e-b481-50a37a3dfb5d-prac-9b3669d9.pdf",
    ),
    (
        "2026-yil fevral", "Five Million AI Leaders", "O‘zbekiston Respublikasi Raqamli texnologiyalar vazirligi",
        "https://omp.aistudy.uz/certificate?id=696d9337-3a2b-479a-0761-08de6fda1b5b",
    ),
    (
        "2026-yil 21-fevral", "AI Essentials", "Saïd Business School, University of Oxford",
        "https://www.coursera.org/account/accomplishments/records/SPTJO4DFEJ3V",
    ),
    (
        "2026-yil 20-fevral", "Introduction to AI", "Google",
        "https://www.coursera.org/account/accomplishments/records/GTE4M27OYLVP",
    ),
    (
        "2026-yil 9-yanvar", "Introduction to Generative AI", "Google Cloud",
        "https://www.coursera.org/account/accomplishments/verify/ECVSZVW1ZCL9",
    ),
    (
        "2024-yil 17-mart", "Accomplishment STAR Techniques for Job Interviews", "Coursera",
        "https://www.coursera.org/account/accomplishments/verify/EXCY2YN8RFXK",
    ),
]
