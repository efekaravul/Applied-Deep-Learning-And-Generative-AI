# 07 - GPT and LLM

🇬🇧 The final lesson of the course — a character-level **ShakespeareGPT** written from scratch — lives in its own repository because it is a standalone project with its own scripts, training workflow and checkpoint:

🇹🇷 Eğitimin son dersi olan, sıfırdan yazılmış karakter seviyesindeki **ShakespeareGPT** kendi script'leri, eğitim iş akışı ve checkpoint'i olan bağımsız bir proje olduğu için ayrı bir repoda tutulur:

👉 **[efekaravul/ShakespeareGPT](https://github.com/efekaravul/ShakespeareGPT)**

| Topic / Konu | Where / Nerede |
| --- | --- |
| Character tokenizer, train/test split, `(x, y)` shifted windows / Karakter tokenizer'ı, eğitim/test bölmesi, kaydırılmış `(x, y)` pencereleri | `dataset.py` |
| Token + position embeddings, causal mask, Pre-LN transformer blocks / Token + pozisyon embedding'leri, nedensel maske, Pre-LN transformer blokları | `model.py` |
| AdamW, warmup, gradient clipping, loss tracking / AdamW, ısınma, gradyan kırpma, kayıp takibi | `train.py` |
| Temperature sampling with `torch.multinomial` / `torch.multinomial` ile sıcaklıklı örnekleme | `model.py` · `generate.py` |
