# E-Ticaret Sepet Sistemi - Pytest Test Otomasyonu

Bu proje, Yazılım Kalite Güvence Testi dersi kapsamında **Pytest** kullanarak geliştirilen bir test otomasyon projesidir.

## Proje Özellikleri

- Unit Testing
- Integration Testing (FastAPI TestClient)
- Database Testing (SQLite)
- Parametrization
- Fixtures ve conftest.py kullanımı
- Coverage Raporu
- Custom Markers

## Çalıştırma Komutları

```bash
# Sanal ortamı aktif etme
venv\Scripts\activate

# Tüm testleri çalıştırma
pytest -v

# Coverage raporu ile çalıştırma
pytest --cov=app --cov-report=html

# API'yi çalıştırma
uvicorn app.main:app --reload