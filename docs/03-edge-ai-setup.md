# 03 · Edge AI setup

> 🇹🇷 **Türkçe:** Bu sayfanın Türkçesi en altta, [buraya tıklayıp](#turkce) **Türkçe** bölümünü açın.

## Install

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install t3-gem-o1-edgeai
sudo reboot
```

The package (~600 MB download, ~1.4 GB installed) brings TIDL, the C7x firmware, TI GStreamer plugins, OpenCV, ONNX Runtime, the TFLite runtime and the build tools. It also adds the `k3-am67a-t3-gem-o1-edgeai-apps.dtbo` overlay to `/boot/uEnv.txt` by itself, so no manual edit was needed.

## Load the environment

The accelerators are used at hardware level, so run as root:

```bash
sudo su
source /opt/t3-edgeai-env
```

```
[INFO] T3 EdgeAI environment successfully loaded!
SOC: j722s | DEVICE: AM67A | SDK: 11_00_00
```

Note the SDK version (**11.00.00**). Models compiled on a PC must use TIDL tools of the **same** version, or the board rejects the artifacts.

## Check the cores

```bash
cat /sys/class/remoteproc/remoteproc*/name
cat /sys/class/remoteproc/remoteproc*/state
```

| Core | State |
|---|---|
| `7e000000.dsp` (C7x) | running |
| `7e200000.dsp` (C7x) | running |
| `78400000.r5f` | running |
| `79000000.r5f` | offline (free for own real-time firmware) |

## Check the runtime

```bash
python3 -c "import onnxruntime as ort; print(ort.get_available_providers())"
```

```
['TIDLExecutionProvider', 'TIDLCompilationProvider', 'CPUExecutionProvider']
```

`TIDLExecutionProvider` runs compiled models on the C7x accelerator. Unsupported layers fall back to the CPU.

## What ships on the image

| Path | Contents |
|---|---|
| `/opt/model_zoo` | Pre-compiled models: YOLOX-nano/s object detection, YOLOX-s human pose, face detection, DeepLabV3 segmentation, MobileNet/RegNet classification |
| `/opt/edgeai-test-data` | Test images and videos |
| `/opt/edgeai-gst-apps` | TI demo apps and configs, incl. `configs/imx219_cam_example.yaml` for the Raspberry Pi Camera v2 |

Next: [benchmark the accelerator](../benchmarks/results.md).

---

<a name="turkce"></a>

<details>
<summary><h2>🇹🇷 Türkçe (açmak için tıklayın)</h2></summary>

## 03 · Edge AI kurulumu

### Kurulum

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install t3-gem-o1-edgeai
sudo reboot
```

Paket (~600 MB indirme, kurulunca ~1,4 GB) TIDL'yi, C7x yazılımını, TI'ın GStreamer eklentilerini, OpenCV'yi, ONNX Runtime'ı, TFLite runtime'ı ve derleme araçlarını getiriyor. `k3-am67a-t3-gem-o1-edgeai-apps.dtbo` overlay'ini de `/boot/uEnv.txt` dosyasına kendisi ekliyor, elle düzenlemeye gerek kalmadı.

### Ortamı yüklemek

Hızlandırıcılar donanım seviyesinde kullanıldığı için root olarak çalıştırın:

```bash
sudo su
source /opt/t3-edgeai-env
```

```
[INFO] T3 EdgeAI environment successfully loaded!
SOC: j722s | DEVICE: AM67A | SDK: 11_00_00
```

SDK sürümünü (**11.00.00**) not edin. Bilgisayarda derlenen modeller **aynı** sürümdeki TIDL araçlarıyla derlenmeli, yoksa kart derlenmiş dosyaları kabul etmiyor.

### Çekirdekleri kontrol etmek

```bash
cat /sys/class/remoteproc/remoteproc*/name
cat /sys/class/remoteproc/remoteproc*/state
```

| Çekirdek | Durum |
|---|---|
| `7e000000.dsp` (C7x) | running |
| `7e200000.dsp` (C7x) | running |
| `78400000.r5f` | running |
| `79000000.r5f` | offline (kendi gerçek zamanlı yazılımım için boşta) |

### Çalışma ortamını kontrol etmek

```bash
python3 -c "import onnxruntime as ort; print(ort.get_available_providers())"
```

```
['TIDLExecutionProvider', 'TIDLCompilationProvider', 'CPUExecutionProvider']
```

`TIDLExecutionProvider`, derlenmiş modelleri C7x hızlandırıcısında çalıştırıyor. Desteklenmeyen katmanlar işlemciye düşüyor.

### İmajla birlikte gelenler

| Yol | İçerik |
|---|---|
| `/opt/model_zoo` | Derlenmiş hazır modeller: YOLOX-nano/s nesne tespiti, YOLOX-s insan pozu, yüz tespiti, DeepLabV3 bölütleme, MobileNet/RegNet sınıflandırma |
| `/opt/edgeai-test-data` | Deneme resimleri ve videoları |
| `/opt/edgeai-gst-apps` | TI demo uygulamaları ve ayar dosyaları; Raspberry Pi Camera v2 için `configs/imx219_cam_example.yaml` dahil |

Sıradaki adım: [hızlandırıcının hız testi](../benchmarks/results.md).

</details>
