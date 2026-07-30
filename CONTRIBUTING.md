# 🤝 Contributing to OmniBrain-n8n / Katkıda Bulunma Rehberi

[Turkish / Türkçe için aşağı kaydırın](#-katkıda-bulunma-rehberi)

Thank you for your interest in contributing to the **OmniBrain-n8n** project! Contributions from the community help make this assistant more robust, efficient, and feature-rich.

---

## 🇬🇧 English Guide

### How to Contribute

#### 1. Reporting Bugs
- Check the [Issues](https://github.com/Azo15/OmniBrain-n8n/issues) tab to ensure the bug hasn't already been reported.
- Open a new issue with a clear title and description, including:
  - Your n8n version.
  - Steps to reproduce the bug.
  - Node error details (if applicable).
  - Screenshots or logs.

#### 2. Suggesting Enhancements
- Open an issue explaining the feature request, why it is needed, and how it should work.

#### 3. Submitting Pull Requests (PRs)
- **Fork** the repository and clone it locally.
- Create a new branch for your change:
  - Feature branch: `feat/your-feature-name`
  - Bugfix branch: `fix/your-bugfix-name`
  - Docs branch: `docs/your-doc-update`
- Make your changes.
- **Exporting n8n Workflow:** If you modified the n8n canvas, export the updated JSON, overwrite `omnibrain_workflow.json` in the root folder, and format it clearly.
- Push your branch to your fork and submit a **Pull Request** targeting the `master` branch.

### Commit Message Guidelines

We follow the **Conventional Commits** specification:
- `feat: ...` for new features or node configuration additions.
- `fix: ...` for node bug fixes or JSON schema updates.
- `docs: ...` for README or documentation updates.
- `refactor: ...` for code optimization or cleaning nodes without changing behavior.

---

## 🇹🇷 Türkçe Rehberi

**OmniBrain-n8n** projesine katkıda bulunmak istediğiniz için teşekkür ederiz! Topluluktan gelen her türlü katkı, bu asistanın daha kararlı, verimli ve zengin özelliklere sahip olmasına yardımcı olur.

### Nasıl Katkıda Bulunabilirsiniz?

#### 1. Hata Bildirimi (Bug Reports)
- Hatanın daha önce bildirilmediğinden emin olmak için [Issues](https://github.com/Azo15/OmniBrain-n8n/issues) sekmesini kontrol edin.
- Net bir başlık ve açıklama içeren yeni bir issue açın:
  - Kullandığınız n8n sürümü.
  - Hatanın tekrarlanma adımları.
  - Hata veren düğümün (node) detayları.
  - Ekran görüntüleri veya loglar.

#### 2. Yeni Özellik Önerileri (Feature Suggestions)
- İstediğiniz özelliğin ne olduğunu, neden gerekli olduğunu ve nasıl çalışması gerektiğini açıklayan yeni bir issue açın.

#### 3. Değişiklikleri Gönderme (Pull Requests)
- Projeyi **Fork** edin ve bilgisayarınıza klonlayın.
- Değişikliğiniz için yeni bir dal (branch) oluşturun:
  - Yeni özellik için: `feat/ozellik-adi`
  - Hata düzeltme için: `fix/hata-adi`
  - Dökümantasyon için: `docs/belge-adi`
- Değişikliklerinizi yapın.
- **n8n İş Akışını Dışa Aktarma:** Eğer n8n tuvalinde değişiklik yaptıysanız, güncel JSON dosyasını dışa aktarın ve ana dizindeki `omnibrain_workflow.json` dosyasının üzerine yazın.
- Dalınızı (branch) kendi fork'unuza push edin ve `master` dalını hedefleyen bir **Pull Request (PR)** açın.

### Commit Mesajı Kuralları

Daha düzenli bir proje geçmişi için **Conventional Commits** standartlarını kullanıyoruz:
- `feat: ...` yeni bir özellik veya düğüm eklendiğinde.
- `fix: ...` düğüm hata düzeltmelerinde veya JSON şema güncellemelerinde.
- `docs: ...` README veya döküman güncellemelerinde.
- `refactor: ...` davranışı değiştirmeden düğümleri optimize etme veya temizleme işlemlerinde.
