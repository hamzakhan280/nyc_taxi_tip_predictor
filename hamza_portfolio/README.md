# Hamza Khan — Professional Portfolio & Services Website

A **professional, advanced UI/UX cross-platform application** built with
**Python** (Flask for web + KivyMD for mobile).

The app is a **personal portfolio & services website** for **Hamza Khan** —
an ERP/Odoo Manager, AI/ML Developer, Web Developer, and IT Professional
based in Swabi, KPK, Pakistan.

---

## 🌐 Live Pages

| Page     | Route        | Description                                |
|----------|--------------|--------------------------------------------|
| Home     | `/`          | Hero, skills highlights, certifications    |
| About    | `/about`     | Bio, experience timeline, skills bars      |
| Services | `/services`  | Service cards with request CTA             |
| Contact  | `/contact`   | Form (client + server validation), info    |

---

## 🎨 Design

- **Color scheme:** Deep navy `#0A1628` · Electric blue `#007BFF` · Gold `#FFD700`
- **Theme:** Dark glassmorphism
- **Typography:** Poppins (Google Fonts)
- **Animations:** AOS.js scroll animations + custom JS counters & typing effect
- **Icons:** Font Awesome 6
- **Layout:** Bootstrap 5 — mobile-first, fully responsive

---

## 🛠 Tech Stack

| Layer      | Technology                                    |
|------------|-----------------------------------------------|
| Backend    | Python · Flask 3                              |
| Templates  | Jinja2 + HTML5                                |
| Styling    | Bootstrap 5 · Custom CSS (glassmorphism)      |
| JS         | AOS.js · Vanilla JS (form, animations)        |
| Mobile     | KivyMD 1.2 (Android, iOS, macOS, Linux, Win)  |
| Prod server| Gunicorn                                      |

---

## 📁 File Structure

```
hamza_portfolio/
├── app.py                          # Flask app entry point
├── requirements.txt                # Web app dependencies
├── README.md                       # This file
├── templates/
│   ├── base.html                   # Base template (navbar + footer)
│   ├── index.html                  # Home page
│   ├── about.html                  # About page
│   ├── services.html               # Services page
│   └── contact.html                # Contact page
├── static/
│   ├── css/
│   │   └── style.css               # Custom dark-theme styles
│   ├── js/
│   │   └── main.js                 # Animations, counters, form AJAX
│   └── images/
│       └── placeholder.png         # Profile photo placeholder
└── mobile/
    ├── main.py                     # KivyMD app (all 4 screens)
    └── requirements_mobile.txt     # Mobile dependencies
```

---

## ⚙️ Prerequisites

- **Python 3.9+**
- **pip**
- (Optional) **virtualenv** / **venv**

---

## 🚀 Web App — Installation & Run

### 1. Navigate to the portfolio directory

```bash
cd hamza_portfolio
```

### 2. Create and activate a virtual environment (recommended)

```bash
# Linux / macOS
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the development server

```bash
python app.py
```

Open your browser at **http://localhost:5001**

### 5. Run with Gunicorn (production)

```bash
gunicorn -w 4 -b 0.0.0.0:5001 app:app
```

---

## 📱 Mobile App (KivyMD) — Installation & Run

### 1. Install mobile dependencies

```bash
cd hamza_portfolio/mobile
pip install -r requirements_mobile.txt
```

### 2. Run on Desktop (Linux / macOS / Windows)

```bash
python main.py
```

### 3. Build Android APK with Buildozer

```bash
# Install buildozer
pip install buildozer

# Go to mobile directory
cd hamza_portfolio/mobile

# Initialise buildozer spec (first time only)
buildozer init

# Edit buildozer.spec — key settings:
#   title      = Hamza Khan Portfolio
#   package.name = hamzaportfolio
#   package.domain = pk.hamzakhan
#   requirements = python3,kivy==2.3.0,kivymd==1.2.0,pillow

# Build APK (debug)
buildozer android debug

# The APK will be in:
#   .buildozer/android/platform/build-armeabi-v7a/dists/hamzaportfolio/
```

> **Note:** Buildozer requires Linux (Ubuntu recommended).
> On macOS/Windows use a Linux Docker container or WSL2.

---

## 📸 Screenshots

> _Screenshots will be added after first deployment._

| Home | About | Services | Contact |
|------|-------|----------|---------|
| ![home](./static/images/placeholder.png) | ![about](./static/images/placeholder.png) | ![services](./static/images/placeholder.png) | ![contact](./static/images/placeholder.png) |

---

## 📜 License

MIT License — © 2026 Hamza Khan. All Rights Reserved.
