# Inference benchmark results

> 🇹🇷 **Türkçe:** Bu sayfanın Türkçesi en altta, [buraya tıklayıp](#turkce) **Türkçe** bölümünü açın.

**Date:** 12 December 2026
**Board:** T3 Gemstone O1 (TI AM67A), T3 Gemstone OS Desktop (Ubuntu 22.04), kernel `6.12.24-ti` PREEMPT_RT
**Stack:** `t3-gem-o1-edgeai`, TI Processor SDK 11.00.00, ONNX Runtime 1.15 with TIDL
**Power:** 5 V / 3 A USB-C supply, no heatsink

## Results

| Model | Input | Runs on | Latency | Throughput |
|---|---|---|---|---|
| `ONR-OD-8200-yolox-nano-lite-mmdet-coco` | 416×416 | C7x accelerator | 10.1 ms | **99.4 FPS** |
| `ONR-OD-8220-yolox-s-lite-mmdet-coco` | 640×640 | C7x accelerator | 34.5 ms | **29.0 FPS** |
| `ONR-OD-8220-yolox-s-lite-mmdet-coco` | 640×640 | Cortex-A53 CPU only | 2525.3 ms | **0.4 FPS** |

TIDL reported `Final number of subgraphs created are : 1, - Offloaded Nodes - 283, Total Nodes - 283` for both accelerated runs: the whole network ran on the accelerator, with no layers falling back to the CPU.

## Method

- Script: [`benchmark.py`](benchmark.py)
- Random input of the model's input shape and type
- 3 warm-up runs, then the average of 50 runs (accelerator) or 5 runs (CPU)
- One model instance, so **one of the two C7x cores** was used
- Inference only. Camera capture, resizing and drawing are not included, so a full camera pipeline will be slower than these numbers.

## Takeaways

- For YOLOX-s at 640×640, the accelerator was **~73× faster** than the CPU (34.5 ms vs 2525 ms).
- YOLOX-s at ~29 FPS is fast enough for real-time detection on a drone. YOLOX-nano leaves headroom for higher frame rates or a second model.
- Running the same network through ONNX Runtime without the TIDL provider makes the hardware look slow. Always check that the provider is active and that all nodes are offloaded.

---

<a name="turkce"></a>

<details>
<summary><h2>🇹🇷 Türkçe (açmak için tıklayın)</h2></summary>

## Çıkarım hız testi sonuçları

**Tarih:** 12 Aralık 2026
**Kart:** T3 Gemstone O1 (TI AM67A), T3 Gemstone OS Desktop (Ubuntu 22.04), `6.12.24-ti` PREEMPT_RT çekirdeği
**Yazılım:** `t3-gem-o1-edgeai`, TI Processor SDK 11.00.00, TIDL destekli ONNX Runtime 1.15
**Güç:** 5 V / 3 A USB-C kaynak, soğutucu yok

### Sonuçlar

| Model | Girdi | Nerede çalıştı | Gecikme | Hız |
|---|---|---|---|---|
| `ONR-OD-8200-yolox-nano-lite-mmdet-coco` | 416×416 | C7x hızlandırıcı | 10,1 ms | **99,4 FPS** |
| `ONR-OD-8220-yolox-s-lite-mmdet-coco` | 640×640 | C7x hızlandırıcı | 34,5 ms | **29,0 FPS** |
| `ONR-OD-8220-yolox-s-lite-mmdet-coco` | 640×640 | Sadece Cortex-A53 işlemci | 2525,3 ms | **0,4 FPS** |

TIDL, hızlandırıcıdaki iki çalıştırmada da `Final number of subgraphs created are : 1, - Offloaded Nodes - 283, Total Nodes - 283` raporladı. Yani ağın tamamı hızlandırıcıda çalıştı, işlemciye düşen katman olmadı.

### Yöntem

- Script: [`benchmark.py`](benchmark.py)
- Modelin girdi boyutunda ve tipinde rastgele veri
- 3 ısınma çalıştırması, ardından 50 çalıştırmanın (hızlandırıcı) ya da 5 çalıştırmanın (işlemci) ortalaması
- Tek model örneği, yani **iki C7x çekirdeğinden biri** kullanıldı
- Sadece çıkarım süresi. Kameradan görüntü alma, boyutlandırma ve çizim dahil değil. Gerçek bir kamera hattı bu sayılardan daha yavaş olacaktır.

### Çıkarımlar

- 640×640 YOLOX-s modelinde hızlandırıcı, işlemciden **~73 kat daha hızlı** (34,5 ms ve 2525 ms).
- ~29 FPS'lik YOLOX-s, drone üzerinde gerçek zamanlı tespit için yeterli. YOLOX-nano ise daha yüksek kare hızı ya da ikinci bir model için pay bırakıyor.
- Aynı ağı ONNX Runtime'da TIDL sağlayıcısı olmadan çalıştırmak donanımı yavaşmış gibi gösteriyor. Her zaman sağlayıcının etkin olduğunu ve bütün düğümlerin hızlandırıcıya aktarıldığını kontrol edin.

</details>
