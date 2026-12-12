# 🔥 Applied Deep Learning & Generative AI

A deep learning study repository, built in the same working style as its sibling repo
[Applied Data Engineering & Machine Learning](https://github.com/efekaravul/Applied-Data-Engineering-And-Machine-Learning):
one numbered learning path, one folder per topic, one commit per study day.

The path starts at advanced Python and PyTorch tensors and ends at a Vision Transformer and a
GPT trained from scratch. Every notebook is documented **bilingually (🇹🇷 Türkçe / 🇬🇧 English)**
and explains the *reasoning*, not just the code. Where a run produces a wrong number, the notebook
says so, shows the corrected value, and explains what made the bug invisible — those write-ups are
deliberately kept rather than quietly fixed, because knowing *how* a silent bug hides is the
transferable skill.

> **Status:** ✅ course completed (December 2026). Milestones in **Featured Work** carry their actual
> measured numbers — nothing is listed there before it has been run. Notebooks whose final training
> cell was not executed say so in their own notes.

---

## 🚀 Featured Work

1. **Multi-Class Classification From Scratch** — a hand-written PyTorch training loop on Iris (`4 → 16 → 16 → 3` ReLU network), stratified split, cross-entropy, a saved 30/30 confusion matrix on a small holdout, and a `state_dict` save/load round-trip.
2. **CNN on CIFAR-10** — linear, ReLU-dense and two-block CNN models on the same local split: ~33.5% → ~29.9% → **~72.4%** mean batch accuracy, showing what convolution adds over dense layers.
3. **TinyVGG on Desert101** — the same CNN pattern on 320 real food photos ends near 38% train / 29% test accuracy (chance 25%). Both losses stay high and close: a textbook *underfitting* case, and the reason the course moves on to transfer learning.
4. **Vision Transformer, Implemented Paper-Faithfully** — patch embedding via a stride-16 convolution, learnable class token and position embeddings, MSA and MLP blocks with residual connections, assembled into ViT-Base and shape-checked step by step on Caltech-101.
5. **ShakespeareGPT** — a character-level decoder-only GPT written from scratch, with the lesson's bugs fixed. A 3.2M-parameter version was trained on a free GitHub Actions CPU runner in 64 minutes; test loss fell from 4.17 (uniform guessing) to **1.50**, and the widening train/test gap after ~4,000 iterations is documented as early overfitting: **[efekaravul/ShakespeareGPT](https://github.com/efekaravul/ShakespeareGPT)**.

---

## 📂 Repository Structure

A numbered learning path, from Python fundamentals to generative models:


*   **`01 - Python Fundamentals and Advanced Python/`** : Core language foundations plus the advanced constructs the rest of the course assumes — comprehensions, functional built-ins, OOP and error handling — closing with the advanced-Python quiz assignment.
*   **`02 - PyTorch Fundamentals/`** : Tensor creation, `dtype`/`shape`/`device`, and the NumPy ↔ tensor bridge; indexing, slicing, `reshape`/`view`/`squeeze`/`permute` and the copy-vs-view distinction; element-wise arithmetic, matrix multiplication and the shape rules behind it, aggregation and broadcasting.
*   **`03 - Model Training and Prediction/`** : Five bilingual notebooks covering linear regression, binary classification, and three-class Iris classification. Regression progresses from manually defined weight/bias to `nn.Linear`; classification covers linear and ReLU networks, stratified splits, tensor shapes, MSE, `BCEWithLogitsLoss` and `CrossEntropyLoss`, SGD and Adam, training/evaluation loops, loss curves, decision boundaries, confusion matrices, and a `state_dict` save/load round-trip with species-name decoding.
*   **`04 - Image Processing and CNN/`** : A bilingual CIFAR-10 introduction (RGB tensor shapes, `ToTensor`, a shared local-CSV `Dataset`, linear/ReLU-dense baselines and a two-block CNN), then TinyVGG on **Desert101** (`ImageFolder`, `TrivialAugmentWide`, loss curves, custom-image prediction) and on **FashionMNIST** (1-channel images, 28 → 14 → 7 shape arithmetic).
*   **`05 - Transfer Learning/`** : **ImageWoof** dog-breed classification with an ImageNet-pretrained EfficientNet-B0 — manual vs. `weights.transforms()` preprocessing, freezing `features`, and replacing the classifier head.
*   **`06 - Vision Transformer/`** : ViT-Base rebuilt from the paper on Caltech-101 — patch arithmetic and visualization, `PatchEmbedding`, class token, position embedding, multi-head self-attention and MLP blocks, the transformer encoder block, the full model, and torchvision's pretrained ViT-B/16.
*   **`07 - GPT and LLM/`** : Pointer to the standalone **[ShakespeareGPT](https://github.com/efekaravul/ShakespeareGPT)** repository — character tokenizer, causal self-attention, next-token prediction, temperature sampling with `torch.multinomial`, and end-to-end training.

Supporting directories and files:

* **`utils/`** : Shared device, training, plotting, and local CIFAR-10 CSV dataset helpers.
* **`data/`** : Local datasets, excluded from Git.
* **`models/`** : Local model weights, excluded from Git.
* **`runs/`** : Local TensorBoard logs, excluded from Git.
* **`requirements.txt`** and **`check_env.py`** : Dependency list and environment checks.

### Training Notebooks / Eğitim Notebook'ları

| Notebook | English | Türkçe |
| --- | --- | --- |
| [pytorch_training_steps.ipynb](03%20-%20Model%20Training%20and%20Prediction/pytorch_training_steps.ipynb) | Manually registered weight and bias; 250 training epochs; training/test loss curves and learned parameters. | Elle kaydedilen ağırlık ve bias; 250 epoch eğitim; eğitim/test kayıp eğrileri ve öğrenilen parametreler. |
| [pytorch_training_structural.ipynb](03%20-%20Model%20Training%20and%20Prediction/pytorch_training_structural.ipynb) | `nn.Linear(1, 1)` with `(N, 1)` float32 tensors; 120 training epochs; test predictions compared visually with true grades. | `(N, 1)` şeklinde float32 tensörlerle `nn.Linear(1, 1)`; 120 epoch eğitim; test tahminlerinin gerçek notlarla görsel karşılaştırması. |
| [linear_data_practice.ipynb](03%20-%20Model%20Training%20and%20Prediction/linear_data_practice.ipynb) | Binary email classification with `2 → 5 → 1` linear layers, no hidden activation, `BCEWithLogitsLoss`, and SGD; 100 epochs; analytical straight decision boundary. | `2 → 5 → 1` doğrusal katmanlarla, gizli aktivasyon olmadan ikili e-posta sınıflandırması; `BCEWithLogitsLoss` ve SGD; 100 epoch; analitik doğru karar sınırı. |
| [nonlinear_data_practice.ipynb](03%20-%20Model%20Training%20and%20Prediction/nonlinear_data_practice.ipynb) | Binary seismic-event classification with `2 → 10 → ReLU → 10 → ReLU → 1`, Adam, and 500 epochs; probability maps on a 300 × 300 grid. | `2 → 10 → ReLU → 10 → ReLU → 1`, Adam ve 500 epoch ile ikili deprem olayı sınıflandırması; 300 × 300 ızgarada olasılık haritaları. |
| [multiclass_classification.ipynb](03%20-%20Model%20Training%20and%20Prediction/multiclass_classification.ipynb) | Four-feature Iris classification with a `4 → 16 → 16 → 3` ReLU network; stratified split, cross-entropy, confusion matrix, checkpoint saving/loading, and new-sample inference. | Dört özellikli Iris sınıflandırması; `4 → 16 → 16 → 3` ReLU ağı, tabakalı bölme, çapraz entropi, karmaşıklık matrisi, model kaydetme/yükleme ve yeni örnek tahmini. |
| [IntroToComputerVision.ipynb](04%20-%20Image%20Processing%20and%20CNN/IntroToComputerVision.ipynb) | Local CIFAR-10 CSV, RGB tensors and batches; linear, ReLU dense and CNN models; ten epochs each, shared evaluation and a prediction gallery. | Yerel CIFAR-10 CSV, RGB tensörler ve mini gruplar; doğrusal, yoğun ReLU ve CNN modelleri; her biri on epoch, ortak değerlendirme ve tahmin galerisi. |
| [Desert101.ipynb](04%20-%20Image%20Processing%20and%20CNN/Desert101.ipynb) | Four dessert classes with `ImageFolder`, flip + `TrivialAugmentWide`, a TinyVGG CNN at 64×64, 10 epochs of Adam, loss/accuracy curves and a custom-image prediction. | `ImageFolder` ile dört tatlı sınıfı, çevirme + `TrivialAugmentWide`, 64×64'te TinyVGG CNN, 10 epoch Adam, kayıp/doğruluk eğrileri ve özel görüntü tahmini. |
| [fashionMNIST.ipynb](04%20-%20Image%20Processing%20and%20CNN/fashionMNIST.ipynb) | Built-in FashionMNIST (60k/10k grayscale images), TinyVGG with `in_channels=1`, reusable train/test steps. | Hazır FashionMNIST (60k/10k gri görüntü), `in_channels=1` ile TinyVGG, yeniden kullanılabilir eğitim/test adımları. |
| [ImageWoof.ipynb](05%20-%20Transfer%20Learning/ImageWoof.ipynb) | Ten dog breeds with a pretrained EfficientNet-B0: model-matched transforms, frozen backbone, new classifier head. | Önceden eğitilmiş EfficientNet-B0 ile on köpek ırkı: modele uygun dönüşümler, dondurulmuş omurga, yeni sınıflandırıcı başlık. |
| [TransformersVit.ipynb](06%20-%20Vision%20Transformer/TransformersVit.ipynb) | ViT-Base built block by block on Caltech-101 (101 classes, 80/20 seeded split), then torchvision's pretrained ViT-B/16. | Caltech-101 üzerinde (101 sınıf, tohumlu 80/20 bölme) blok blok kurulan ViT-Base, ardından torchvision'ın önceden eğitilmiş ViT-B/16 modeli. |

**English:** Each non-empty code cell is preceded by English and Turkish Markdown explanations. Run the cells in order with the notebook folder as the working directory so `../data/` resolves correctly. Supply the CSV files locally; datasets are excluded from Git:

**Türkçe:** Her dolu kod hücresinin önünde İngilizce ve Türkçe Markdown açıklamaları bulunur. `../data/` yolunun doğru çözülmesi için notebook klasörünü çalışma dizini olarak kullanıp hücreleri sırayla çalıştır. CSV dosyalarını yerel olarak sağla; veri setleri Git'e dahil değildir:

| Notebook(s) | Required local file / Gerekli yerel dosya |
| --- | --- |
| `pytorch_training_steps`, `pytorch_training_structural` | `data/06-study_hours_grades.csv` |
| `linear_data_practice` | `data/08-email_classification_svm.csv` |
| `nonlinear_data_practice` | `data/08-seismic_activity_svm.csv` |
| `multiclass_classification` | `data/09-iris.csv` — `Id`, four measurement columns, and `Species` / `Id`, dört ölçüm sütunu ve `Species` |
| `IntroToComputerVision` | `data/train.csv` — `label` plus 3072 channel-first pixel columns / `label` ve kanal öncelikli 3072 piksel sütunu |
| `Desert101` | `data/desert101/{train,test}/<class>/*.jpg` and `data/baklava.png` |
| `fashionMNIST` | `data/FashionMNIST/raw/` (set `download=True` once / bir kez `download=True` yap) |
| `ImageWoof` | `imagewoof200/{train,test}/<breed>/` next to the notebook / notebook'un yanında |
| `TransformersVit` | `caltech-101/<class>/` next to the notebook / notebook'un yanında |

**English:** The vision helper holds out the last 10,000 labeled CSV rows and caches reconstructed images in `data/train.npz`; this is a custom split, not the official CIFAR-10 test set. Saved mean batch accuracies are approximately 33.46% (linear), 29.90% (ReLU dense), and 72.35% (CNN). Unequal final batch sizes are not sample-weighted, and optimizer settings differ between models. Iris shows a saved 30/30 confusion matrix on a small, repeatedly monitored holdout. These are existing run outputs, not newly reproduced benchmark results. The notes explain these limits, the Iris mode-switch typo, and checkpoint dependencies without changing the original code.

**Türkçe:** Görü yardımcısı etiketli CSV’nin son 10.000 satırını ayırır ve oluşturulan görüntüleri `data/train.npz` dosyasında önbellekler; bu özel bir bölmedir, resmî CIFAR-10 test kümesi değildir. Kayıtlı ortalama grup doğrulukları yaklaşık %33,46 (doğrusal), %29,90 (yoğun ReLU) ve %72,35 (CNN) seviyesindedir. Son grubun farklı boyutu örnek sayısıyla ağırlıklandırılmaz; modellerin optimizasyon ayarları da farklıdır. Iris, küçük ve sürekli izlenen bir kümede kayıtlı 30/30 karmaşıklık matrisi gösterir. Bunlar mevcut çalıştırma çıktılarıdır; yeniden üretilmiş kıyaslama sonuçları değildir. Notlar özgün kodu değiştirmeden bu sınırları, Iris mod değiştirme yazım hatasını ve model kaydının bağımlılıklarını açıklar.

**English:** The two binary classification notebooks explain why stacked linear layers still give a linear boundary, why the loss receives logits while accuracy uses labels, and how ReLU enables nonlinear boundaries. They also document existing code details: the PyTorch seed is set after model creation; the nonlinear loop does not restore `train()` each epoch; its plot colors probabilities without explicitly drawing the 0.5 contour. The two exercises use different datasets, so their accuracy scores are not a controlled comparison of architectures.

**Türkçe:** İki ikili sınıflandırma notebook'u, ardışık doğrusal katmanların neden doğrusal sınır verdiğini, kaybın neden logits ve doğruluğun neden etiket kullandığını, ReLU'nun doğrusal olmayan sınırları nasıl mümkün kıldığını anlatır. Mevcut kod ayrıntıları da açıklanır: PyTorch tohumu model oluşturulduktan sonra ayarlanır; doğrusal olmayan döngü her epoch'ta `train()` moduna dönmez; grafik 0.5 konturunu açıkça çizmeden olasılıkları renklendirir. İki alıştırma farklı veri setleri kullandığından doğrulukları mimarilerin kontrollü karşılaştırması değildir.

**English:** The image notebooks of sections 04–06 add a ⚠️ note wherever the saved code has a bug or a mismatch — test-time augmentation in Desert101, a `2048` vs. `1280` head size in ImageWoof, a missing `Normalize` in the ViT training transform, and training cells that were never executed — without rewriting the original code.

**Türkçe:** 04–06 bölümlerinin görüntü notebook'ları, kayıtlı kodda bir hata ya da uyumsuzluk olan her yere ⚠️ notu ekler — Desert101'de test sırasında veri çoğaltma, ImageWoof'ta `2048` / `1280` başlık boyutu, ViT eğitim dönüşümünde eksik `Normalize` ve hiç çalıştırılmamış eğitim hücreleri — özgün kodu yeniden yazmadan.

The classification notebooks use colored step headers, section labels, language headings, and learning-path tables for easier navigation. / Sınıflandırma notebook'ları kolay takip için renkli adım başlıkları, bölüm etiketleri, dil başlıkları ve öğrenme rotası tabloları kullanır.


---

## 🛠️ Technical Skills & Stack

**Languages & Core Libraries:** Python 3.12 · `PyTorch` · `TorchVision` · `torchinfo` · `torchmetrics` · `NumPy` · `Pandas` · `Scikit-Learn` · `Matplotlib` · `Seaborn` · `OpenCV` · `Transformers` · `TensorBoard` · Jupyter · PyCharm · Git

* **PyTorch Fundamentals:** Tensor creation and `dtype`/`device` management, shape manipulation (`reshape`, `view`, `permute`, `squeeze`), broadcasting and matrix multiplication, autograd and the computation graph, and device-agnostic CPU/GPU code
* **Neural Network Building Blocks:** `nn.Module` subclassing, `nn.Sequential`, linear layers, activation functions (ReLU, Sigmoid, Tanh, Softmax), loss functions matched to the output layer (`MSELoss`, `BCEWithLogitsLoss`, `CrossEntropyLoss`), and optimizers (SGD, Momentum, RMSProp, Adam)
* **Training Discipline:** The hand-written training loop, `train()`/`eval()` mode switching, `inference_mode()`, learning-rate selection, over/underfitting diagnosis read off loss curves, and `state_dict`-based checkpointing
* **Computer Vision:** Images as tensors, `torchvision.transforms` and data augmentation, custom `Dataset`/`DataLoader` pipelines, convolution/pooling and output-shape arithmetic, VGG-style CNN architectures, and pretrained-model fine-tuning
* **Transfer Learning:** Backbone freezing vs. full fine-tuning, classifier-head replacement, and reusing a pretrained model's own preprocessing transforms rather than improvising new ones
* **Transformers:** Attention and multi-head self-attention, positional encoding, layer normalization and residual connections; Vision Transformer patch embedding, class token and position embeddings; decoder-only GPT with causal masking, next-token prediction, and temperature-controlled `multinomial` sampling
* **Experiment Tracking:** TensorBoard-logged runs compared against each other, with `set_seed()` reproducibility so a difference between two runs is attributable to the change and not to the shuffle
* **Software Engineering:** Modular repository architecture with a shared `utils/` package, Git version control with Conventional Commits, one commit per study day, and bilingual (🇹🇷/🇬🇧) technical documentation on every notebook

---

📫 **Contact:** [efekaravul@gmail.com](mailto:efekaravul@gmail.com) · [Kaggle](https://www.kaggle.com/efekaravul) · [GitHub](https://github.com/efekaravul)
