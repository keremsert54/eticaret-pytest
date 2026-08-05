# 🛒 E-Commerce Cart Test Automation: FastAPI & Pytest

[![CI / Pytest & Coverage](https://github.com/keremsert54/eticaret-pytest/actions/workflows/tests.yml/badge.svg)](https://github.com/keremsert54/eticaret-pytest/actions)
![Python Version](https://img.shields.io/badge/python-3.11-blue.svg)
![Coverage](https://img.shields.io/badge/coverage-91%25-brightgreen.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688.svg)
![Pytest](https://img.shields.io/badge/pytest-9.1.1-green.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

[ 🇬🇧 English ](#english) | [ 🇹🇷 Türkçe ](#türkçe)

---

<a name="english"></a>
## 🇬🇧 English Description

### 🎯 Purpose & Overview
**E-Commerce Cart Test Automation: FastAPI & Pytest** is a comprehensive test automation suite and backend service individually developed for a realistic E-Commerce Cart System under the scope of Software Quality Assurance. The project demonstrates a strong understanding of Test-Driven Development (TDD) principles, test isolation strategies, and automated quality assurance processes designed to ensure reliability, prevent regressions, and maintain high code quality.

### 📌 Project Highlights & Core Scope
- **Unit Testing:** Validation of core business logic, discount rules, and cart operations.
- **Integration Testing:** End-to-end API endpoint verification using FastAPI's `TestClient`.
- **Boundary Value Analysis (BVA):** Rigorous edge-case testing for zero values, negative quantities, stock depletion limits, and threshold conditions.
- **Parameterized Testing:** Highly efficient testing across multiple execution scenarios leveraging `@pytest.mark.parametrize`.
- **Error Handling & Exception Testing:** Defensive validation and error handling for invalid payloads and unexpected state failures.
- **Database Isolation:** Clean and isolated execution environments achieved using dedicated `pytest` fixtures with in-memory SQLite instances.
- **Code Coverage Analysis:** Achieved **91% total code coverage** tracked via `pytest-cov`.

### 🛠️ Technical Stack
- **Framework:** FastAPI (Modern Python web framework)
- **Database & ORM:** SQLAlchemy with SQLite
- **Data Validation:** Pydantic v2
- **Testing & QA:** Pytest + pytest-cov (**91% Overall Coverage**)
- **Architecture:** Layered Structure (Models, Schemas, CRUD, API Endpoints)
- **CI/CD & Automation:** GitHub Actions

---

<a name="türkçe"></a>
## 🇹🇷 Türkçe Açıklama

### 🎯 Proje Amacı ve Özet
**E-Commerce Cart Test Automation: FastAPI & Pytest**, Yazılım Kalite Güvence prensipleri doğrultusunda gerçekçi bir E-Ticaret Sepet Sistemi için bireysel olarak geliştirilmiş uçtan uca test otomasyon paketi ve backend servis projesidir. Proje; Test Odaklı Geliştirme (TDD) prensiplerini, test izolasyon stratejilerini ve kod kalitesini koruyarak regresyonları önleyen otomatize kalite güvence süreçlerini vurgulamaktadır.

### 📌 Proje Kapsamı ve Öne Çıkan Süreçler
- **Birim (Unit) Testler:** Temel iş mantıklarının, indirim kurallarının ve sepet hesaplama adımlarının doğrulanması.
- **Entegrasyon Testleri:** FastAPI `TestClient` kullanılarak API uç noktalarının (endpoints) uçtan uca test edilmesi.
- **Sınır Değer Analizi (Boundary Value Analysis - BVA):** Sıfır ve negatif miktar girdileri, stok sınırları ve sınır durumların (*edge cases*) detaylı analizi.
- **Parametreli Testler (Parameterized Testing):** `@pytest.mark.parametrize` kullanılarak birden fazla test senaryosunun dinamik ve verimli şekilde koşturulması.
- **Hata Yönetimi (Error Handling):** Geçersiz şema girdileri, kısıt ihlalleri ve özel istisnaların (*exceptions*) savunmacı yaklaşımla doğrulanması.
- **Veri Tabanı İzolasyonu:** `pytest` fikstürleri (*fixtures*) ve bellek içi (in-memory) SQLite kullanılarak temiz ve izole test ortamının sağlanması.
- **Kod Kapsama Analizi (Code Coverage):** `pytest-cov` ile **%91 genel kapsama oranına** ulaşılması.

### 🛠️ Teknoloji Yığını
- **Web Framework:** FastAPI
- **Veri Tabanı & ORM:** SQLAlchemy, SQLite
- **Veri Doğrulama:** Pydantic v2
- **Test & Kalite (QA):** Pytest + pytest-cov (**%91 Kapsama**)
- **Mimari:** Katmanlı Mimari / Layered Structure (Models, Schemas, CRUD, API Endpoints)
- **CI/CD:** GitHub Actions

---

## 📌 Project Architecture / Proje Mimarisi

```text
eticaret-pytest/
├── .github/
│   └── workflows/
│       └── tests.yml                 # GitHub Actions CI/CD Pipeline
├── app/
│   ├── __init__.py
│   ├── main.py                       # FastAPI application entrypoint
│   ├── models.py                     # SQLAlchemy database models
│   ├── schemas.py                    # Pydantic v2 validation schemas
│   ├── crud.py                       # Database CRUD operations layer
│   └── services.py                   # Business logic & cart operations
├── tests/
│   ├── __init__.py
│   ├── conftest.py                   # Pytest DB fixtures & isolated test clients
│   ├── test_unit_cart.py            # Unit tests & Boundary Value Analysis (BVA)
│   ├── test_integration_api.py      # FastAPI TestClient endpoint integration tests
│   └── test_parameterized.py        # Parameterized tests with @pytest.mark.parametrize
├── htmlcov/                          # Generated HTML Coverage reports
├── .gitignore
├── pytest.ini                        # Pytest setup configuration
├── requirements.txt                  # Python dependencies
└── README.md                         # Documentation

🧪 Testing & CI/CD / Test & Otomasyon
# Run all test suites / Tüm testleri çalıştırın:
pytest -v

# Run with detailed coverage report / Coverage raporu oluşturarak çalıştırın:
pytest --cov=app --cov-report=html

🚀 Installation & Setup / Kurulum ve Çalıştırma
1.Clone the Repository / Repozitoyu Klonlayın
git clone [https://github.com/keremsert54/eticaret-pytest.git](https://github.com/keremsert54/eticaret-pytest.git)
cd eticaret-pytest

2.Create & Activate Virtual Environment / Sanal Ortamı Oluşturun
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

3.Install Dependencies / Bağımlılıkları Yükleyin
pip install -r requirements.txt

4.Run Test Suite / Testleri Çalıştırın
pytest -v

👤 Developer / Geliştirici
Kerem Sert

Information Systems Engineering Student at Piri Reis University (3rd Year)

🌐 Portfolio: keremsert.com.tr
💼 LinkedIn: linkedin.com/in/keremsert
💻 GitHub: github.com/keremsert54

📄 License / Lisans
This project is licensed under the MIT License - © 2026 Kerem Sert
