# Ilyosbek Valixonov

Bir sahifali shaxsiy portfolio. Sahifa Python’da Streamlit bilan yozilgan.
Pillow portretni doira ichida ko‘rsatadi. Rasmlar va shriftlar loyiha ichida saqlanadi.
API kaliti yoki ma’lumotlar bazasi kerak emas.

## Kompyuterda ishga tushirish

Python 3.11 yoki undan yangi versiya kerak. Terminalda `app.py` joylashgan papkani oching.
`.streamlit/config.toml` ham shu papkada qolishi kerak.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address=127.0.0.1
```

### Linux yoki macOS

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py --server.address=127.0.0.1
```

Brauzerda [mahalliy sahifani](http://127.0.0.1:8501) oching. Agar 8501 porti band bo‘lsa,
terminalda ko‘rsatilgan manzilni ishlating. Dastur ishlayotgan terminalda `Ctrl+C` uni to‘xtatadi.

## Matnni yangilash

| Fayl | Nimani o‘zgartirish mumkin |
| --- | --- |
| `content.py` | Ism, qisqa tanishtiruv, aloqa manzillari, ta’lim, ish, loyihalar, ko‘nikmalar va sertifikatlar |
| `app.py` | Bo‘limlar tartibi va joylashuvi |
| `.streamlit/config.toml` | Ranglar, shriftlar va sahifa oraliqlari |
| `assets/` | Portret, loyihalar rasmlari va ikonalar |
| `static/` | Inter va Manrope shriftlari hamda litsenziyalari |

Yangi loyihani qo‘shish uchun `content.py` ichidagi `PROJECTS` ro‘yxatida SignBridge
yozuvini nusxalang. Nom, muddat, havola, rasm nomi, tavsif va vazifalaringizni yangilang.
Rasmni `assets/` ichiga joylang. Fayl nomidagi katta-kichik harflar kod bilan bir xil bo‘lsin.

`EDUCATION`, `EXPERIENCE` va `ACHIEVEMENTS` ro‘yxatlariga mos ravishda ta’lim,
ish tajribasi va yutuqlarni eng yangisidan boshlab kiriting. Har bir yozuvda
`name`, `direction`, `date` va `icon` maydonlari bor; `url`, `technologies`
va `topics` kerak bo‘lganda qo‘shiladi.
`SKILLS` ko‘nikmalarni guruhlaydi. `CERTIFICATES` ro‘yxatiga yangi sertifikatni
sana, nom, tashkilot va tasdiqlovchi havola bilan birinchi o‘ringa qo‘shing.

## Tekshirish

Testlar sahifa sarlavhasi, bo‘limlar tartibi, vaqt chizig‘i, loyiha havolalari,
ko‘nikmalar va sertifikatlar sahifada to‘g‘ri ko‘rsatilishini tekshiradi.

- Windows uchun `.\.venv\Scripts\python.exe -m unittest -v`
- Linux va macOS uchun `.venv/bin/python -m unittest -v`

## Manbalar

Tuzilish uchun [Andrej Karpathy sayti](https://karpathy.ai/) namuna bo‘ldi.
Ranglar, shriftlar, sun’iy intellekt yordamida tayyorlangan portret
va ijtimoiy tarmoq belgilari [avvalgi portfolio](https://ilyosbek-valixonov-portfolio.valixonov-ai.chatgpt.site/)dan olindi.

- Ta’lim va ish tarixi muallif bergan ma’lumotlarga asoslangan. [Tanlov natijalarini universitet e’lon qilgan](https://fstu.uz/event/750).
- [LinkedIn ko‘nikmalari](https://www.linkedin.com/in/ilyosbek-valikhanov-1666472b1/details/skills/) va [sertifikatlar](https://www.linkedin.com/in/ilyosbek-valikhanov-1666472b1/details/certifications/) asosida tegishli bo‘limlar tayyorlandi. Mohirdev sanasi sertifikatning o‘zidan olindi.
- SignBridge belgisi va ilova tavsifi [Google Play](https://play.google.com/store/apps/details?id=uz.translator.ishora_tech) sahifasidan olindi.
- [Najot Ta’lim](https://najottalim.uz/apple-icon.png), [School 21](https://school21.uz/assets/images/favicon/apple-touch-icon.png) va [Mohirdev](https://mohirdev.uz/favicon.svg) belgilari rasmiy saytlardan olindi.
- `car.svg`, `web.svg` va `award.svg` uchun [Google Material Icons](https://github.com/google/material-design-icons) belgilarining rang va o‘lchamlari moslashtirildi. Apache 2.0 litsenziyasi `assets/material-icons-license.txt` faylida.
