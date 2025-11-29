# ChatbotAI Web Test Automation

Selenium + unittest + Page Object Model (POM) ile ChatbotAI web sitesi için oluşturulmuş otomasyon test projesi.

## Proje Yapısı

```
genieAiWebSiteCase/
├── pages/
│   ├── __init__.py
│   ├── base_page.py          # Temel sayfa sınıfı
│   └── chat_page.py           # Chat sayfası page object
├── tests/
│   ├── __init__.py
│   └── test_chatbot_main_flow.py  # Ana test senaryoları
├── utils/
│   ├── __init__.py
│   ├── config.py              # Konfigürasyon ayarları
│   └── driver_factory.py      # WebDriver yönetimi
├── screenshots/               # Test ekran görüntüleri
├── requirements.txt           # Python bağımlılıkları
├── .gitignore
└── README.md
```

## Özellikler

- **Page Object Model (POM)** tasarım deseni
- **unittest** framework ile test yönetimi
- **Selenium WebDriver** ile web otomasyonu
- Otomatik ekran görüntüsü alma (hata durumlarında)
- Chrome, Firefox, Safari tarayıcı desteği
- Headless mode desteği
- WebDriver otomatik yönetimi (webdriver-manager)

## Kurulum

### Gereksinimler

- Python 3.8+
- pip

### Adımlar

1. Virtual environment aktif edin:
```bash
source .venv/bin/activate  # Mac/Linux
# veya
.venv\Scripts\activate  # Windows
```

2. Bağımlılıkları yükleyin:
```bash
pip install -r requirements.txt
```

## Kullanım

### Testleri Çalıştırma

Tüm testleri çalıştır:
```bash
python -m unittest tests/test_chatbot_main_flow.py
```

Belirli bir testi çalıştır:
```bash
python -m unittest tests.test_chatbot_main_flow.TestChatbotMainFlow.test_01_open_website
```

Verbose mode ile çalıştır:
```bash
python -m unittest tests/test_chatbot_main_flow.py -v
```

### Konfigürasyon

`utils/config.py` dosyasından ayarları değiştirebilirsiniz:

```python
# Tarayıcı seçimi
BROWSER = "chrome"  # chrome, firefox, safari

# Headless mode
HEADLESS = False

# Timeout süreleri
IMPLICIT_WAIT = 10
EXPLICIT_WAIT = 20

# Test mesajı
TEST_MESSAGE = "Merhaba, nasılsın?"
```

## Test Senaryoları

### 1. Website Açma Testi
- ChatbotAI sitesini açar
- URL doğrulaması yapar
- Chat input alanının görünür olduğunu kontrol eder

### 2. Mesaj Gönderme ve Yanıt Alma
- Siteyi açar
- Mesaj gönderir
- AI yanıtını bekler ve doğrular
- Mesajların görüntülendiğini kontrol eder

### 3. Çoklu Mesaj Testi
- Ardışık birden fazla mesaj gönderir
- Her mesaj için AI yanıtını bekler
- Tüm mesajların kaydedildiğini doğrular

### 4. Chat Fonksiyonalite Testi
- Genel chat özelliklerini test eder
- Input, output ve yanıt mekanizmalarını doğrular

## Ekran Görüntüleri

Testler sırasında otomatik olarak ekran görüntüleri alınır:
- Her test adımında: `screenshots/01_homepage_loaded.png`, vs.
- Hata durumlarında: `screenshots/error_<test_name>.png`

## Page Object Model Yapısı

### BasePage
Tüm sayfa nesneleri için temel sınıf:
- Element bulma metodları
- Tıklama, yazma, bekleme işlemleri
- Ekran görüntüsü alma
- Scroll işlemleri

### ChatPage
Chat sayfası için özel metodlar:
- `send_message()` - Mesaj gönderme
- `wait_for_ai_response()` - AI yanıtını bekleme
- `get_all_messages()` - Tüm mesajları alma
- `verify_message_sent()` - Mesaj doğrulama

## Tarayıcı Desteği

Desteklenen tarayıcılar:
- **Chrome** (önerilen) - Otomatik ChromeDriver yönetimi
- **Firefox** - Otomatik GeckoDriver yönetimi
- **Safari** - macOS yerleşik Safari sürücüsü

## Sorun Giderme

### WebDriver bulunamıyor
```bash
# webdriver-manager otomatik olarak driver'ları indirir
# Manuel indirme gerekmez
```

### Element bulunamıyor hatası
- Timeout sürelerini artırın (`config.py`)
- Sayfanın tam yüklendiğinden emin olun
- Element locator'larını kontrol edin

### Safari için
Safari'de automation etkinleştirin:
```bash
safaridriver --enable
```

## Lisans

Bu proje test amaçlı oluşturulmuştur.