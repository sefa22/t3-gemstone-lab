# T3 Gemstone Lab

> 🇹🇷 **Türkçe:** Bu sayfanın Türkçesi en altta, [buraya tıklayıp](#turkce) **Türkçe** bölümünü açın.

Hands-on notes, scripts and benchmarks from getting to know the **T3 Gemstone O1** single-board computer (TI AM67A): bring-up, peripherals, the AI accelerator and the real-time cores.

This repo is my **board lab**. My own projects that build on it (vision-based tracking, drone modules) live in **separate repositories** and are linked here as they are published.

<p align="center">
  <img src="images/board-angled.jpg" width="640" alt="T3 Gemstone O1 development board">
</p>

## Why this board

The T3 Gemstone O1 puts a Linux-capable application processor, real-time cores and a deep-learning accelerator on one board, together with the sensors a flight controller needs:

| Part | Details |
|---|---|
| SoC | TI AM67A: 4× Cortex-A53 @ 1.4 GHz, 2× Cortex-R5F @ 800 MHz |
| AI accelerator | 2× C7x DSP + MMA, 2 + 2 = **4 TOPS** |
| GPU | 50 GFLOPS |
| Memory / storage | 4 GB LPDDR4, 32 GB eMMC, microSD, M.2 2280 (NVMe) |
| On-board sensors | ICM-20948 IMU, BMP390 barometer, HDC2010 humidity/temperature |
| Connectivity | Gigabit Ethernet, CAN, Wi-Fi, Bluetooth, 2× MIPI CSI/DSI, HDMI |
| Power | USB-C PD (5–9 V / 3 A) or DC screw terminal (5–12 V / 5 A) |

Official product page: <https://t3gemstone.org/tr/products/o1>

## Benchmark: accelerator vs. CPU

Object-detection models from the on-board model zoo, timed with [`benchmarks/benchmark.py`](benchmarks/benchmark.py) (inference only, one C7x core, random input):

| Model | Runs on | Latency | Throughput |
|---|---|---|---|
| YOLOX-nano-lite, 416×416 | C7x accelerator | 10.1 ms | **99.4 FPS** |
| YOLOX-s-lite, 640×640 | C7x accelerator | 34.5 ms | **29.0 FPS** |
| YOLOX-s-lite, 640×640 | Cortex-A53 CPU only | 2525 ms | **0.4 FPS** |

All 283 of 283 network nodes were offloaded to the accelerator. For the same model, the accelerator was about **73× faster** than the CPU. Details and method: [`benchmarks/results.md`](benchmarks/results.md).

## What's in this repo

| Path | Contents |
|---|---|
| [`docs/01-flashing-emmc.md`](docs/01-flashing-emmc.md) | Writing the OS to eMMC over USB DFU, boot-switch (SW2/SW3) settings with photos |
| [`docs/02-connectivity-and-power.md`](docs/02-connectivity-and-power.md) | USB gadget, Ethernet, Wi-Fi (`nmcli`), serial console, powering the board |
| [`docs/03-edge-ai-setup.md`](docs/03-edge-ai-setup.md) | Installing the Edge AI stack and checking that the accelerators are up |
| [`docs/04-command-reference.md`](docs/04-command-reference.md) | Every PowerShell and board command I used, in one place |
| [`benchmarks/`](benchmarks/) | Inference benchmark script and results |
| [`projects/`](projects/) | Board experiments, one folder each (roadmap below) |
| [`images/`](images/) | My own photos of the board and boot switches, Gem Imager screenshots |

## Setup at a glance

- **OS:** T3 Gemstone OS (Desktop), Ubuntu 22.04 based, written to eMMC with T3 Gemstone Image Writer 1.2.0
- **Kernel:** `6.12.24-ti`, `PREEMPT_RT`, aarch64
- **Edge AI:** `t3-gem-o1-edgeai` package, TI Processor SDK **11.00.00** (SoC `j722s` / AM67A)
- **Runtimes:** ONNX Runtime with `TIDLExecutionProvider`, TFLite runtime, DLR

## Roadmap

- [x] Flash the OS to eMMC, bring up USB / Ethernet / Wi-Fi
- [x] Install the Edge AI stack and benchmark the accelerator
- [ ] Read the on-board IMU and barometer over I2C
- [ ] GPIO and PWM from Linux (LED, servo)
- [ ] Camera bring-up (IMX219), live object detection with GStreamer
- [ ] Compile a custom YOLOX model for TIDL 11.0 and run it on the accelerator
- [ ] Real-time code on the free R5F core, Linux ↔ R5F messaging over RPMsg
- [ ] CAN bus on the on-board interface

Bigger projects built on these skills (vision-based object tracker, drone vision module) get their own repositories.

## Author

**Sefa Yılmaz**: embedded software, computer vision, drones
GitHub: [@sefa22](https://github.com/sefa22) · See also: [stm32-drivers-and-examples](https://github.com/sefa22/stm32-drivers-and-examples)

## License

Code and documentation in this repository are released under the [MIT License](LICENSE). Photos are my own.

---

<a name="turkce"></a>

<details>
<summary><h2>🇹🇷 Türkçe (açmak için tıklayın)</h2></summary>

## T3 Gemstone Lab

**T3 Gemstone O1** tek kartlı bilgisayarını (TI AM67A) tanırken tuttuğum uygulamalı notlar, scriptler ve hız testleri: kurulum, çevre birimleri, yapay zekâ hızlandırıcısı ve gerçek zamanlı çekirdekler.

Bu repo benim **kart laboratuvarım**. Bunun üzerine kurduğum kendi projelerim (görüntü tabanlı takip, drone modülleri) **ayrı repolarda** duruyor, yayınladıkça buraya linklerini ekliyorum.

<p align="center">
  <img src="images/board-angled.jpg" width="640" alt="T3 Gemstone O1 geliştirme kartı">
</p>

### Neden bu kart

T3 Gemstone O1; Linux çalıştırabilen bir uygulama işlemcisini, gerçek zamanlı çekirdekleri ve bir derin öğrenme hızlandırıcısını, bir uçuş kontrolcüsünün ihtiyaç duyduğu sensörlerle birlikte tek kartta topluyor:

| Bileşen | Ayrıntı |
|---|---|
| SoC | TI AM67A: 4× Cortex-A53 @ 1,4 GHz, 2× Cortex-R5F @ 800 MHz |
| Yapay zekâ hızlandırıcısı | 2× C7x DSP + MMA, 2 + 2 = **4 TOPS** |
| GPU | 50 GFLOPS |
| Bellek / depolama | 4 GB LPDDR4, 32 GB eMMC, microSD, M.2 2280 (NVMe) |
| Kart üstü sensörler | ICM-20948 IMU, BMP390 barometre, HDC2010 nem/sıcaklık |
| Bağlantı | Gigabit Ethernet, CAN, Wi-Fi, Bluetooth, 2× MIPI CSI/DSI, HDMI |
| Güç | USB-C PD (5–9 V / 3 A) ya da DC vidalı klemens (5–12 V / 5 A) |

Resmi ürün sayfası: <https://t3gemstone.org/tr/products/o1>

### Hız testi: hızlandırıcı ve işlemci

Kartta hazır gelen model havuzundaki nesne tespiti modelleri, [`benchmarks/benchmark.py`](benchmarks/benchmark.py) ile ölçüldü (sadece çıkarım süresi, tek C7x çekirdeği, rastgele girdi):

| Model | Nerede çalıştı | Gecikme | Hız |
|---|---|---|---|
| YOLOX-nano-lite, 416×416 | C7x hızlandırıcı | 10,1 ms | **99,4 FPS** |
| YOLOX-s-lite, 640×640 | C7x hızlandırıcı | 34,5 ms | **29,0 FPS** |
| YOLOX-s-lite, 640×640 | Sadece Cortex-A53 işlemci | 2525 ms | **0,4 FPS** |

Ağın 283 düğümünün 283'ü de hızlandırıcıya aktarıldı. Aynı modelde hızlandırıcı, işlemciden yaklaşık **73 kat daha hızlı** çalıştı. Ayrıntılar ve yöntem: [`benchmarks/results.md`](benchmarks/results.md).

### Repoda neler var

| Yol | İçerik |
|---|---|
| [`docs/01-flashing-emmc.md`](docs/01-flashing-emmc.md) | İşletim sistemini USB DFU ile eMMC'ye yazma, fotoğraflı boot anahtarı (SW2/SW3) ayarları |
| [`docs/02-connectivity-and-power.md`](docs/02-connectivity-and-power.md) | USB gadget, Ethernet, Wi-Fi (`nmcli`), seri konsol, kartın beslenmesi |
| [`docs/03-edge-ai-setup.md`](docs/03-edge-ai-setup.md) | Edge AI paketinin kurulumu ve hızlandırıcıların çalıştığının kontrolü |
| [`docs/04-command-reference.md`](docs/04-command-reference.md) | Kullandığım bütün PowerShell ve kart komutları, tek yerde |
| [`benchmarks/`](benchmarks/) | Çıkarım hız testi scripti ve sonuçlar |
| [`projects/`](projects/) | Kart deneyleri, her biri kendi klasöründe (aşağıdaki yol haritası) |
| [`images/`](images/) | Kartın ve önyükleme anahtarlarının kendi çektiğim fotoğrafları, Gem Imager ekran görüntüleri |

### Kısaca kurulum

- **İşletim sistemi:** T3 Gemstone OS (Desktop), Ubuntu 22.04 tabanlı, T3 Gemstone Image Writer 1.2.0 ile eMMC'ye yazıldı
- **Çekirdek:** `6.12.24-ti`, `PREEMPT_RT`, aarch64
- **Edge AI:** `t3-gem-o1-edgeai` paketi, TI Processor SDK **11.00.00** (SoC `j722s` / AM67A)
- **Çalışma ortamları:** `TIDLExecutionProvider` destekli ONNX Runtime, TFLite runtime, DLR

### Yol haritası

- [x] İşletim sistemini eMMC'ye yazmak, USB / Ethernet / Wi-Fi bağlantılarını kurmak
- [x] Edge AI paketini kurmak ve hızlandırıcının hız testini yapmak
- [ ] Kart üstündeki IMU'yu ve barometreyi I2C ile okumak
- [ ] Linux'tan GPIO ve PWM kullanmak (LED, servo)
- [ ] Kamerayı (IMX219) çalıştırmak, GStreamer ile canlı nesne tespiti
- [ ] Kendi YOLOX modelimi TIDL 11.0 için derleyip hızlandırıcıda çalıştırmak
- [ ] Boştaki R5F çekirdeğinde gerçek zamanlı kod, Linux ↔ R5F arasında RPMsg ile haberleşme
- [ ] Kart üstündeki arayüzle CAN haberleşmesi

Bu becerilerin üzerine kurulan büyük projeler (görüntü tabanlı nesne takipçisi, drone görüntü işleme modülü) kendi repolarında yer alacak.

### Yazar

**Sefa Yılmaz**: gömülü yazılım, görüntü işleme, drone
GitHub: [@sefa22](https://github.com/sefa22) · Diğer repom: [stm32-drivers-and-examples](https://github.com/sefa22/stm32-drivers-and-examples)

### Lisans

Bu repodaki kodlar ve belgeler [MIT Lisansı](LICENSE) ile yayınlanmıştır. Fotoğraflar bana aittir.

</details>
