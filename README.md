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
├── requirements.txt           # Python paketleri
├── .gitignore
└── README.md
```

## Özellikler

- **Page Object Model (POM)** tasarım deseni
- **unittest** framework ile test yönetimi
- **Selenium WebDriver** ile web otomasyonu
- AI model seçimi (GPT-5 Nano)
- Otomatik scroll ile mesaj geçmişi kontrolü
- Otomatik ekran görüntüsü alma (her adımda ve hatalarda)
- Chrome, Firefox, Safari tarayıcı desteği
- Headless mode desteği
- WebDriver otomatik yönetimi

## Kurulum

### Gereksinimler

- Python 3.8+
- pip

### Adımlar

1. Projeyi klonlayın ve dizine girin:
```bash
cd genieAiWebSiteCase
```

2. Virtual environment aktif edin:
```bash
source .venv/bin/activate  # Mac/Linux
# veya
.venv\Scripts\activate  # Windows
```

3. Bağımlılıkları yükleyin:
```bash
pip install -r requirements.txt
```

## Kullanım

### Testleri Çalıştırma

Tüm testleri çalıştır:
```bash
python -m unittest tests/test_chatbot_main_flow.py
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

## Test Senaryosu

### Ana Test Akışı (test_chatbot_main_flow)

**Step 1: Website Açma**
- ChatbotAI sitesini açar
- URL doğrulaması yapar
- Chat input alanının görünür olduğunu kontrol eder
- Screenshot: `step1_homepage_loaded.png`

**Step 1.5: Model Seçimi**
- Model arama inputunu bulur
- "GPT-5 Nano" modelini aratır
- İlk sonucu seçer
- Screenshot: `step1_5_model_selected.png`

**Step 2: İlk Mesaj Gönderme**
- Belirlenen test mesajını gönderir
- Mesajın gönderildiğini doğrular
- AI yanıtını bekler (max 30 saniye)
- Mesaj sayısını kontrol eder
- Screenshot: `step2_message_sent.png`, `step2_ai_response.png`

**Step 3: İkinci Mesaj Gönderme**
- "Python nedir?" mesajını gönderir
- Mesajın gönderildiğini doğrular
- AI yanıtını bekler
- Toplam mesaj sayısını kontrol eder
- Screenshot: `step3_second_message.png`

**Step 4: Chat Fonksiyonalite Kontrolü**
- Chat input alanının hala görünür olduğunu kontrol eder
- Son mesajın içeriğini ve uzunluğunu kontrol eder
- Screenshot: `chatbot_final_test.png`

## Ekran Görüntüleri

Testler sırasında otomatik olarak ekran görüntüleri alınır:
- `step1_homepage_loaded.png` - Ana sayfa yüklendikten sonra
- `step1_5_model_selected.png` - Model seçildikten sonra
- `step2_message_sent.png` - İlk mesaj gönderildikten sonra
- `step2_ai_response.png` - AI yanıtı alındıktan sonra
- `step3_second_message.png` - İkinci mesaj gönderildikten sonra
- `chatbot_final_test.png` - Test tamamlandıktan sonra
- `error_test_chatbot_main_flow.png` - Hata durumunda

## Page Object Model Yapısı

### BasePage
Tüm sayfa nesneleri için temel sınıf:
- Element bulma metodları
- Tıklama, yazma, bekleme işlemleri
- Ekran görüntüsü alma
- Scroll işlemleri

### ChatPage
Chat sayfası için özel metodlar:
- `select_model(model_name)` - AI model seçimi
- `send_message(message)` - Mesaj gönderme
- `wait_for_ai_response(timeout)` - AI yanıtını bekleme
- `get_all_messages()` - Tüm mesajları alma (scroll ile)
- `get_last_message()` - Son mesajı alma
- `verify_message_sent(message_text)` - Mesaj doğrulama
- `is_chat_input_visible()` - Chat input görünürlük kontrolü

## Tarayıcı Desteği

Desteklenen tarayıcılar:
- **Chrome** (önerilen) - Otomatik ChromeDriver yönetimi
- **Firefox** - Otomatik GeckoDriver yönetimi
- **Safari** - macOS yerleşik Safari sürücüsü

## Test Kaydı

Örnek test çalıştırma videosu:
[Test Execution Recording](https://drive.google.com/file/d/1e0zO9iGcIUVkWAUzdAojLmk9URjkHdfT/view?usp=sharing)