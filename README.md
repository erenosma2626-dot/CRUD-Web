# Stajyer CRUD Projesi — İletişim Yazılım

Auth destekli, hem MSSQL hem MongoDB üzerinde CRUD işlemleri yapabilen,
Docker Compose ile ayağa kalkan uçtan uca web uygulaması.

## Teknolojiler
- Backend: Python, FastAPI
- Frontend: React.js
- Veritabanı: MSSQL, MongoDB
- Altyapı: Docker, Docker Compose

## Mimari

React frontend, FastAPI backend'ine HTTP istekleri atar. Backend, auth
(bcrypt + JWT) ile korunur. CRUD işlemlerinde, istek üzerindeki `db_choice`
parametresine göre (`mssql` ya da `mongo`), bir repository/adapter katmanı
üzerinden MSSQL veya MongoDB'ye yazılır/okunur. Tüm servisler (backend,
frontend, MSSQL, MongoDB) Docker Compose ile tek komutla ayağa kalkar.

## Çalıştırma

Gereksinim: Docker Desktop kurulu olmalı.

Proje kök dizininde:

```bash
docker compose up --build
```

İlk çalıştırmada image'ların derlenmesi biraz zaman alabilir. Tüm servisler
ayağa kalktıktan sonra:

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Backend interaktif dokümantasyon: http://localhost:8000/docs

Durdurmak için: `Ctrl+C`, ardından `docker compose down` (verileri de silmek
istersen `docker compose down -v`).

## Yol haritası / ilerleme

- [x] **Faz 0 — Ortam hazırlığı**
  - [x] Conda ortamı oluşturuldu (`stajyer-crud`)
  - [x] Proje klasör yapısı kuruldu
  - [x] Git reposu başlatıldı
- [x] **Faz 1 — Backend iskeleti**
  - [x] FastAPI temel yapı + health-check endpoint
  - [x] Hata yönetimi altyapısı (400/401/404/500 standart response)
- [x] **Faz 2 — Authentication**
  - [x] Kullanıcı modeli (MSSQL, SQLAlchemy)
  - [x] Register endpoint'i (bcrypt hash + hata kontrolü)
  - [x] Login endpoint'i + JWT token üretimi
  - [x] Token doğrulama (korumalı endpoint'ler)
- [x] **Faz 3 — Veritabanı katmanı**
  - [x] MSSQL bağlantısı + model
  - [x] MongoDB bağlantısı + model
  - [x] Repository/adapter soyutlama katmanı
- [x] **Faz 4 — Frontend**
  - [x] Login/Register sayfaları
  - [x] CRUD arayüzü (ekleme, listeleme, silme)
  - [x] Form validasyonu (bos alan, sifre uzunlugu)
  - [x] Responsive tasarım (CSS ile)
- [x] **Faz 5 — Dockerization**
  - [x] Backend Dockerfile
  - [x] Frontend Dockerfile
  - [x] docker-compose.yml tamamlama
- [ ] **Faz 6 — Temizlik ve teslim**
  - [ ] Kod temizliği
  - [ ] Zip'leyip teslim