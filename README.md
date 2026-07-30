# 🤖 OmniBrain-n8n (Full Architecture)

OmniBrain-n8n, 0 TL bütçe (tamamen ücretsiz katmanlar / Free Tier) prensibiyle çalışan, Telegram üzerinden yönetilen gelişmiş bir multimedya ve teknik içerik asistanıdır (Omni-Assistant). 

Bu asistan; ses kayıtlarını deşifre eder, görselleri/devre şemalarını analiz eder, dokümanları işler ve düz metin sorgularını yüksek zekalı LLM'ler vasıtasıyla yanıtlayarak Notion veritabanınıza kaydeder.

---

## 🧭 Genel Mimari ve Akış Diyagramı

```mermaid
graph TD
    A[Telegram Trigger] --> B{Switch Type}
    B -->|0: Voice| C_Voice[Set Voice File Info]
    B -->|1: Photo| C_Photo[Set Photo File Info]
    B -->|2: Document| C_Doc[Set Doc File Info]
    B -->|3: Other| C_IsText{Is Text? IF}

    C_IsText -->|True| G_Text[Format Text Input]
    C_IsText -->|False| G_Fallback[Fallback Handler]

    C_Voice --> D[Telegram getFile & Download File]
    C_Photo --> D
    C_Doc --> D

    D --> E{Switch File Type}
    E -->|0: Voice| F_Rename[Rename Voice File]
    E -->|1: Photo| F_ExtractPhoto[Extract from File]
    E -->|2: Document| F_ExtractDoc[Extract Doc File]

    F_Rename --> G_Whisper[Groq Whisper]
    F_ExtractPhoto --> G_Vision[Gemini Vision]
    F_ExtractDoc --> G_Doc[Gemini Doc Parser]

    G_Whisper --> H_FormatVoice[Format Voice Input]
    G_Vision --> H_FormatPhoto[Format Photo Input]
    G_Doc --> H_FormatDoc[Format Doc Input]

    G_Text --> I[Prepare Groq Body]
    H_FormatVoice --> I
    H_FormatPhoto --> I
    H_FormatDoc --> I

    I --> J[Groq Llama 3.3]
    J --> K[Parse AI Response]
    K --> L{Should Save to DB? IF}
    L -->|True| M[Save to Notion]
    L -->|False| N[Telegram Send Message]
    M --> O[Append Success Message]
    O --> N
    G_Fallback --> N
```

---

## 🛠️ Mimari İyileştirmeler ve v1.x Uyumluluk Notları

İş akışının n8n v1.x üzerinde kararlı çalışması için aşağıdaki kritik mimari çözümler uygulanmıştır:

1. **`filesystem v2` Uyumluluğu:** 
   n8n v1.x sürümleri büyük ikili (binary) dosyaları RAM yerine geçici diskte (`filesystem v2`) depolar. Bu nedenle `Gemini Vision` ve `Gemini Doc Parser` düğümlerine gitmeden önce **`Extract from File`** düğümleri kullanılarak dosyalar güvenli bir şekilde Base64 metnine dönüştürülmüştür.
2. **Uzantı Uyuşmazlığı Çözümü (OGA ➡️ OGG):** 
   Telegram ses kayıtlarını `.oga` uzantısıyla gönderir. Groq Whisper API ise bu uzantıyı kabul etmez. Araya eklenen **`Rename Voice File`** (Code) düğümü ile dosya adı `voice.ogg` olarak güncellenerek transkripsiyon hatası giderilmiştir.
3. **Tırnak ve Satır Sonu Kaçış Çözümü:** 
   Metin girdilerinde ve yapay zeka analizlerinde yer alan çoklu satır (`\n`) ve tırnak (`"`) işaretlerinin HTTP Request JSON yapısını bozmasını engellemek için, Groq isteği öncesine **`Prepare Groq Body`** düğümü yerleştirilmiştir. İstek gövdesi tamamen JavaScript nesnesi olarak oluşturulmuş ve n8n'e `JSON.stringify` ile otomatik paketletilmiştir.
4. **Sticker / Konum Filtresi (Is Text?):** 
   Yazı içermeyen Sticker, Konum gibi mesajların yapay zekaya boş sorgu olarak gidip hatalı cevaplar üretmesini engellemek için **`Is Text?`** (IF) düğümü yerleştirilmiştir. Metin içermeyen mesajlar doğrudan en alttaki **`Fallback Handler`**'a yönlendirilerek kullanıcıya kibar bir uyarı mesajı gönderilmesi sağlanmıştır.
5. **Döküman Format Desteği:**
   Google Gemini API, Microsoft Word (`.docx`) formatını doğrudan desteklemez. Sistemde döküman analizi yapılabilmesi için dosyaların **PDF (`.pdf`)** veya **Düz Metin (`.txt`)** formatında bota yüklenmesi gerekmektedir.

---

## 🔑 Kullanılan Servisler ve Kurulum Adımları

Tüm servisler **ücretsiz katmanlar** üzerinden çalışmaktadır:

1. **Telegram Bot Token:** [@BotFather](https://t.me/BotFather) aracılığıyla oluşturulan botun token'ıdır.
2. **Groq API Key:** [Groq Console](https://console.groq.com/) üzerinden alınır. Hızlı ses deşifresi (`whisper-large-v3`) ve ana mantık analizi (`llama-3.3-70b-versatile`) için kullanılır.
3. **Gemini API Key:** [Google AI Studio](https://aistudio.google.com/) üzerinden alınır. Görsel/OCR ve döküman analizi (`gemini-flash-latest`) için kullanılır.
4. **Notion Entegrasyonu:** [Notion Integrations](https://www.notion.so/my-integrations) üzerinden oluşturulan API Key ve ilgili veritabanı ID'si (`3accb08efa2280d88ee0f32d302505f6`).

---

## ⚙️ n8n Üzerinde Tanımlanması Gereken Kimlik Bilgileri (Credentials)

İş akışının güvenli ve hatasız çalışması için n8n panelinizde şu credentials tanımlarını yapmanız gerekir:

1. **Telegram Bot API:**
   - **Type:** Telegram Bot API
   - **Token:** `8603419021:AAG9Ju1AoCtBCkKBnKopOYVWLBbqzuJxReU` (veya kendi bot token'ınız)
2. **Groq API Key (Header Auth / Manuel HTTP Header):**
   - **Header Name:** `Authorization`
   - **Header Value:** `Bearer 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` (veya kendi Groq API Key'iniz)
3. **Gemini API Key (Manuel URL Parameter):**
   - Düğümlerin URL sonuna `?key=AQ.Ab8RN6KwUYVjmGg0pg_k3kJs8TVaPvfDkXNpe4B9ZHBHrr2UKg` şeklinde eklenir.
4. **Notion API (Yerleşik n8n Entegrasyonu):**
   - **Type:** Notion API
   - Notion entegrasyon token'ınızı girin (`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`) ve veritabanınıza erişim izni verin.

---

## 🗄️ Notion Veritabanı (Database) Şeması

İş akışının veritabanına başarıyla kayıt yapabilmesi için Notion veritabanınızda aşağıdaki kolonların (Properties) tam olarak bu isimlerle tanımlanmış olması gerekir:

| Özellik Adı (Property Name) | Özellik Türü (Property Type) | Açıklama |
| :--- | :--- | :--- |
| **Title** | `Title` (Başlık) | Notun/Görevin başlığı (AI tarafından otomatik üretilir) |
| **Content** | `Text` / `Rich Text` (Metin) | Not içeriği, deşifre metni veya OCR detayları |
| **Category** | `Select` (Seçim) | `Task`, `Idea`, `Technical` veya `General` değerlerini alır |

> [!IMPORTANT]
> Veritabanınızı oluşturduktan sonra Notion sayfasının sağ üstündeki `...` (üç nokta) -> `Connections` -> `Connect to` altından oluşturduğunuz entegrasyonu seçerek veritabanına erişim yetkisi vermeyi unutmayın.

---

## 🚀 Başlangıç

1. `omnibrain_workflow.json` dosyasını indirin.
2. n8n arayüzünde sağ üstteki menüden **Import from File** seçeneğini seçerek bu dosyayı yükleyin.
3. İlgili düğümlerde (Nodes) credentials seçimlerini yapın.
4. İş akışını sağ üstteki **Publish** butonuna basarak aktif konuma getirin.
