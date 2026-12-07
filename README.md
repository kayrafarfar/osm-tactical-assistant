# OSM Tactical Assistant

**Online Soccer Manager (OSM) için kanıta dayalı, kullanıcı kontrollü bir AI yardımcı menajer Skill'i.** Kadro ve rakip değerlendirmesi, maç planı, transfer önceliği ve maç geçmişi incelemesinde yardımcı olur. Kullanıcının oyun hesabına erişmez ve oyun içinde işlem yapmaz.

## İlkeler

- Ekranda görülen veya kullanıcı tarafından sağlanan veriyi çıkarımlardan ve topluluk iddialarından ayırır.
- Kaynağı, doğrulama yöntemini, tarihi ve oyun sürümünü mümkün olduğunda kaydeder; bilinmeyen mekanikleri doğrulanmış gerçekler gibi sunmaz.
- Kadro, rakip, maç koşulları ve kullanılabilir taktik seçeneklerine göre riskleri açıklanmış alternatifler üretir.
- Maç geçmişinden aşırı nedensellik çıkarmaz ve küçük örneklemleri kanıt saymaz.
- Kullanıcının dilinde kısa, anlaşılır ve uygulanabilir yanıt verir.

> **Önemli:** Önceki sürümdeki sayısal ekonomi, form ve taktik karşılaştırma iddialarının kaynak, yöntem ve tarihi yoktu. Bu iddialar denetlenerek doğrulanmamış olarak işaretlendi ve rehberden çıkarıldı. `references/claim-audit.md` bu eski iddiaları yalnızca denetim izi için alıntılar; güncel tavsiye değildir. Depoda şu anda doğrulanmış OSM mekaniği kaydı bulunmuyor.

## Kurulum

Bu depodaki `SKILL.md`, Skill biçimini tanıyan ajanlar için ana talimat dosyasıdır. Ajanınızın Skill kurulum yönergelerini izleyerek `SKILL.md` dosyasını ve ilişkili `references/`, `schemas/` içeriklerini birlikte yerleştirin. Örnek yollar:

- Claude Code: `.claude/skills/osm-tactical-assistant/SKILL.md`
- Codex: `$CODEX_HOME/skills/osm-tactical-assistant/SKILL.md`

Diğer ajanların `SKILL.md` desteğini ve kurulum yolunu ilgili ürün belgelerinden doğrulayın. [Agent Skills belirtimi](https://agentskills.io/) ortak `SKILL.md` biçimini açıklar; bu depodaki her ajana özgü yükleyici ayrıca test edilmemiştir.

## Kullanım

OSM ekran görüntülerini veya ilgili bilgileri ajanla paylaşarak örneğin şunları isteyin:

- “Kadromu pozisyonlara göre değerlendir; yedek derinliğindeki açıkları ve transfer önceliklerini sırala.”
- “Bir sonraki maç için iki taktik seçeneği sun; kadromuzu, rakibi, saha durumunu ve oyuncuların uygunluğunu dikkate al.”
- “Bu maç kayıtlarını karşılaştır. Kesin bir nedensellik iddiasında bulunmadan benzer ve farklı koşulları açıkla.”

Ajan, yalnızca sonucu değiştirebilecek eksik bilgileri sorar. Okunamayan alanları tahmin etmez ve eksik verinin öneriyi nasıl etkilediğini belirtir.

## Başvuru belgeleri ve veriler

| Yol | Amaç |
|---|---|
| `SKILL.md` | Ana iş akışı, kanıt kuralları ve yanıt biçimi |
| `references/mechanics-and-economy.md` | Doğrulanmamış mekanik uydurmadan kadro ve transfer kararı verme |
| `references/tactics-and-counters.md` | Koşullu maç planı ve geçmiş sonuçları dikkatle değerlendirme |
| `references/claim-audit.md` | Önceki sürümdeki mekanik ve taktik iddialarının tek tek denetimi |
| `schemas/evidence-record.schema.json` | Kaynak, yöntem, kapsam ve statü içeren mekanik kanıt kayıtları |
| `schemas/match-observation.schema.json` | Kullanıcının sağladığı/gözlemlediği maç sonucu ve koşulları |
| `data/evidence/` | Kanıt JSON kayıtları |
| `data/matches/` | Maç gözlem JSON kayıtları |

Kayıtlara yalnızca gerçekten bilinen bilgileri ekleyin. Kanıt türünü, kaynağı ve yöntemi yazın; mümkünse oyun sürümü/platformu ile gözlem tarihini belirtin. Çelişkili kanıtları gizlemeyin. JSON Schema doğrulaması yalnızca yapıyı ve alan biçimlerini denetler; mekaniğin doğruluğunu kanıtlamaz. Depoda şu anda örnek maç veya mekanik kanıt verisi yoktur.

## Kontroller

Python 3.11+ ile depo kök dizininde çalıştırın:

```shell
python -m pip install -r requirements-dev.txt
python scripts/validate_data.py
python -m unittest discover -s tests
```

GitHub Actions, veri JSON Schema doğrulamasını, bağlantı denetimini ve birim testlerini Python 3.12 üzerinde çalıştırır. Testler belgelerdeki bozuk yerel bağlantıları da saptar.

## Kanıt gönderme

Yeni veya çelişkili iddialar için `.github/ISSUE_TEMPLATE/evidence-submission.yml` şablonunu kullanın. Ekran/kaynak, kontrol tarihi, oyun sürümü/platformu, deneme sayısı ve sınırlamaları mümkün olduğunca ekleyin. Kaynaksız bir iddiayı doğrulanmış rehber bilgisi olarak eklemeyin.
