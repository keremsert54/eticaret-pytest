# E-Ticaret Sepet Sistemi - Pytest Test Otomasyonu

Pytest framework'ü kullanılarak geliştirilen kapsamlı bir test otomasyon projesi.

![Coverage](https://img.shields.io/badge/Coverage-91%25-brightgreen)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688)

## 📋 Proje Hakkında

Bu proje, **Yazılım Kalite Güvence** dersi kapsamında geliştirilmiştir. Bir e-ticaret sepet sisteminin:

- Unit Testleri
- Boundary Value Analysis
- Integration Testleri (FastAPI)
- Error Handling
- Code Coverage

kapsamında test edilmesini amaçlamaktadır.

## 🛠 Teknolojiler

- **Python 3.11**
- **FastAPI** (Web API)
- **SQLAlchemy** (ORM)
- **Pydantic v2**
- **SQLite** (Test DB)
- **Pytest** + pytest-cov

## 🚀 Kurulum

```bash
# 1. Repoyu klonla
git clone https://github.com/keremsert54/eticaret-pytest.git
cd eticaret-pytest

# 2. Sanal ortam oluştur
python -m venv venv
venv\Scripts\activate

# 3. Bağımlılıkları yükle
pip install -r requirements.txt

# 4. Testleri çalıştır
pytest -v

# Coverage raporu ile çalıştır
pytest --cov=app --cov-report=html