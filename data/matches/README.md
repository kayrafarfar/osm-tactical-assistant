# Match observations

Bu dizine her `.json` dosyasında bir maç gözlemi ekleyin. Kök dizinden
`python scripts/validate_data.py` çalıştırarak
`schemas/match-observation.schema.json` şemasına göre doğrulayın.

Yalnızca kullanıcı tarafından sağlanan veya ekrandan gözlemlenen bilgileri
kaydedin; okunmayan değerleri tahmin etmek yerine `observation_notes` içinde
belirtin. `hypothesis_note` olası açıklamaları kaydetmek içindir, kanıtlanmış
nedensellik değildir. Küçük veya farklı koşullardaki maç örnekleri bir taktiğin
sonuca neden olduğunu göstermez.
