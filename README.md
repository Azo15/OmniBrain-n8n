# 🤖 OmniBrain-n8n

OmniBrain-n8n, 0 TL bütçe (tamamen ücretsiz katmanlar / Free Tier) prensibiyle çalışan, Telegram üzerinden yönetilen gelişmiş bir multimedya ve teknik içerik asistanıdır (Omni-Assistant). 

Bu asistan; ses kayıtlarını deşifre eder, görselleri/OCR verilerini/devre şemalarını analiz eder, dokümanları işler ve düz metin sorgularını yüksek zekalı LLM'ler vasıtasıyla yanıtlayarak isteğe bağlı olarak Notion veya Google Sheets veritabanınıza kaydeder.

---

## 🧭 Genel Mimari ve Akış Diyagramı

```mermaid
graph TD
    A[Telegram Trigger] --> B{Switch Node}
    B -->|Voice| C_Voice[file_id Al]
    B -->|Photo| C_Photo[file_id Al]
    B -->|Document| C_Doc[file_id Al]
    B -->|Text| C_Text[Düz Metin İşleme]

    C_Voice --> D[Telegram getFile & Download Binary]
    C_Photo --> D
    C_Doc --> D

    D --> E{Dosya Türü Ayrımı}
    E -->|Voice| F_Whisper[Groq Whisper-large-v3]
    E -->|Photo| F_Gemini[Gemini 1.5 Flash Vision]
    E -->|Document| F_Doc[Gemini 1.5 Flash Doc Parser]

    C_Text --> G[Groq Llama-3.3-70b-versatile]
    F_Whisper --> G
    F_Gemini --> G
    F_Doc --> G

    G --> H[Code Node: JSON Standardizer]
    H --> I{Switch: Not / Görev mi?}
    I -->|Evet| J[Notion / Google Sheets Entegrasyonu]
    I -->|Hayır| K[Telegram Response Node]
    J --> K
```

---

## 🔑 Kullanılan Servisler ve Kurulum Adımları

Tüm servisler **ücretsiz katmanlar** üzerinden çalışmaktadır:

1. **Telegram Bot Token:** [@BotFather](https://t.me/BotFather) aracılığıyla oluşturulan botun token'ıdır.
2. **Groq API Key:** [Groq Console](https://console.groq.com/) üzerinden alınır. Hızlı transkripsiyon (`whisper-large-v3`) ve metin mantık analizi (`llama-3.3-70b-versatile`) için kullanılır.
3. **Gemini API Key:** [Google AI Studio](https://aistudio.google.com/) üzerinden alınır. Görsel/OCR ve doküman analizleri (`gemini-1.5-flash`) için kullanılır.
4. **Notion Entegrasyonu:** [Notion Integrations](https://www.notion.so/my-integrations) üzerinden oluşturulan API Key ve ilgili veritabanı ID'si.

---

## ⚙️ n8n Üzerinde Tanımlanması Gereken Kimlik Bilgileri (Credentials)

İş akışının güvenli ve hatasız çalışması için n8n panelinizde şu credentials tanımlarını yapmanız gerekir:

1. **Telegram Bot API:**
   - **Type:** Telegram Bot API
   - **Token:** `8603419021:AAG9Ju1AoCtBCkKBnKopOYVWLBbqzuJxReU` (veya kendi bot token'ınız)
2. **Groq API Key (Header Auth):**
   - **Type:** Header Auth
   - **Name:** `groqApi`
   - **Header Name:** `Authorization`
   - **Header Value:** `Bearer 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` (veya kendi Groq API Key'iniz)
3. **Gemini API Key (Query Auth):**
   - **Type:** Query Auth
   - **Name:** `geminiApi`
   - **Parameter Name:** `key`
   - **Parameter Value:** `AQ.Ab8RN6KwUYVjmGg0pg_k3kJs8TVaPvfDkXNpe4B9ZHBHrr2UKg` (veya kendi Gemini API Key'iniz)
4. **Notion API (Yerleşik n8n Entegrasyonu):**
   - **Type:** Notion API
   - Notion entegrasyon şifrenizi girin ve veritabanınıza erişim izni verin.

---

## 🗄️ Notion Veritabanı (Database) Şeması

İş akışının veritabanına başarıyla kayıt yapabilmesi için Notion veritabanınızda aşağıdaki kolonların (Properties) tam olarak bu isimlerle tanımlanmış olması gerekir:

| Özellik Adı (Property Name) | Özellik Türü (Property Type) | Açıklama |
| :--- | :--- | :--- |
| **Title** | `Title` (Başlık) | Notun/Görevin başlığı (AI tarafından otomatik üretilir) |
| **Content** | `Text` / `Rich Text` (Metin) | Not içeriği, deşifre metni veya OCR detayları |
| **Category** | `Select` (Seçim) | `Task`, `Idea`, `Technical` veya `General` değerlerini alır |

> [!IMPORTANT]
> Veritabanınızı oluşturduktan sonra Notion sayfasının sağ üstündeki `...` (üç nokta) -> `Connections` -> `Connect to` altından oluşturduğunuz entegrasyonu seçerek veritabanına erişim yetkisi verin.

---

## 🚀 Başlangıç

1. `omnibrain_workflow.json` dosyasını indirin.
2. n8n arayüzünde sağ üstteki menüden **Import from File** seçeneğini seçerek bu dosyayı yükleyin.
3. İlgili düğümlerde (Nodes) credentials seçimlerini yapın.
4. İş akışını **Active** konumuna getirin.
