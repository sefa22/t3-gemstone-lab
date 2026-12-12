# 04 · Command reference

> 🇹🇷 **Türkçe:** Bu sayfanın Türkçesi en altta, [buraya tıklayıp](#turkce) **Türkçe** bölümünü açın.

Every command I used while bringing up the board, in the order I needed them. `<board-ip>` is the address shown by `ip -br a`, `<router-ip>` is the home router.

## On the PC (Windows PowerShell)

| Command | What it does |
|---|---|
| `ping 192.168.7.2` | Is the board up on the USB-C gadget link? |
| `ssh gemstone@192.168.7.2` | Log in over USB-C |
| `ssh gemstone@<board-ip>` | Log in over Ethernet or Wi-Fi |
| `scp file.py gemstone@<board-ip>:~/` | Copy a file to the board's home folder |

The first SSH login to a new address asks *"Are you sure you want to continue connecting?"*. Answer `yes`. If it says the key is already known under another address (for example `192.168.7.2`), it is the same board.

Serial console instead of SSH: PuTTY → *Serial* → the adapter's COM port → speed **115200**.

> The prompt tells you where you are: `PS C:\...>` is the PC, `gemstone@...:~$` is the board, `root@...#` is the board as root.

## On the board

### System and network

| Command | What it does |
|---|---|
| `uname -a` | Kernel version (`6.12.24-ti`, `PREEMPT_RT`) |
| `ip -br a` | Every network interface and its address, one line each |
| `cat /sys/class/net/eth0/carrier` | `1` = Ethernet cable detected, `0` = no cable |
| `ping -c 10 <router-ip>` | Quality of the local link (Wi-Fi/Ethernet) |
| `ping -c 3 google.com` | Internet access |
| `nmcli dev wifi list` | Scan Wi-Fi networks |
| `sudo nmcli dev wifi connect "SSID" password "PASS"` | Join and remember a Wi-Fi network |
| `nmcli con show` | Saved networks |
| `sudo nmtui` | Menu-based network setup |
| `sudo timedatectl set-timezone Europe/Istanbul` | Set the local time zone (the image starts in UTC) |

### Updates and power

| Command | What it does |
|---|---|
| `sudo apt update && sudo apt upgrade -y` | Update all packages |
| `sudo dpkg --configure -a` | Finish an interrupted install |
| `sudo reboot` | Restart (SSH drops, reconnect after ~1–2 min) |
| `sudo poweroff` | Shut down. Unplug only after the blinking LED stops |
| `cat /sys/class/thermal/thermal_zone*/temp` | Temperatures in millidegrees (`52000` = 52 °C) |
| `watch -n 1 cat /sys/class/thermal/thermal_zone*/temp` | Live temperatures, `Ctrl+C` to stop |

### Edge AI

| Command | What it does |
|---|---|
| `sudo apt install t3-gem-o1-edgeai` | Install the Edge AI stack, then `sudo reboot` |
| `cat /boot/uEnv.txt` | Check the `overlays=` line (the package adds the Edge AI overlay) |
| `sudo su` then `source /opt/t3-edgeai-env` | Become root and load the Edge AI environment |
| `cat /sys/class/remoteproc/remoteproc*/name` | List the C7x and R5F cores |
| `cat /sys/class/remoteproc/remoteproc*/state` | `running` / `offline` for each core |
| `python3 -c "import onnxruntime as ort; print(ort.get_available_providers())"` | Look for `TIDLExecutionProvider` |
| `ls /opt/model_zoo` | Pre-compiled models |

### Running the benchmark from this repo

```bash
git clone https://github.com/sefa22/t3-gemstone-lab
cd t3-gemstone-lab/benchmarks
sudo su
source /opt/t3-edgeai-env
python3 benchmark.py /opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416
python3 benchmark.py /opt/model_zoo/ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640
python3 benchmark.py /opt/model_zoo/ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640 cpu
```

## Tips

- Paste multi-line commands one at a time. After `sudo su`, the next pasted line can be swallowed by the password prompt.
- Change Wi-Fi settings over Ethernet, USB or serial, never over the Wi-Fi link you are changing.
- When the board runs from a charger instead of the PC, `192.168.7.2` is gone. Use `<board-ip>`.

---

<a name="turkce"></a>

<details>
<summary><h2>🇹🇷 Türkçe (açmak için tıklayın)</h2></summary>

## 04 · Komut rehberi

Kartı ayağa kaldırırken kullandığım bütün komutlar, ihtiyaç duyduğum sırayla. `<kart-ip>` adresi `ip -br a` çıktısında görünen adres, `<modem-ip>` ise evdeki modemin adresi.

### Bilgisayarda (Windows PowerShell)

| Komut | Ne yapar |
|---|---|
| `ping 192.168.7.2` | Kart USB-C üzerinden açık mı? |
| `ssh gemstone@192.168.7.2` | USB-C üzerinden giriş |
| `ssh gemstone@<kart-ip>` | Ethernet ya da Wi-Fi üzerinden giriş |
| `scp dosya.py gemstone@<kart-ip>:~/` | Kartın ana klasörüne dosya kopyalama |

Yeni bir adrese ilk SSH girişinde *"Are you sure you want to continue connecting?"* sorusu gelir, `yes` yazın. Anahtarın başka bir adreste (örneğin `192.168.7.2`) zaten bilindiğini söylüyorsa karşınızdaki aynı karttır.

SSH yerine seri konsol: PuTTY → *Serial* → dönüştürücünün COM portu → hız **115200**.

> Satırın başı nerede olduğunuzu gösterir: `PS C:\...>` bilgisayar, `gemstone@...:~$` kart, `root@...#` kartta root.

### Kartta

#### Sistem ve ağ

| Komut | Ne yapar |
|---|---|
| `uname -a` | Çekirdek sürümü (`6.12.24-ti`, `PREEMPT_RT`) |
| `ip -br a` | Bütün ağ arayüzleri ve adresleri, her biri tek satırda |
| `cat /sys/class/net/eth0/carrier` | `1` = Ethernet kablosu algılandı, `0` = kablo yok |
| `ping -c 10 <modem-ip>` | Yerel bağlantının (Wi-Fi/Ethernet) kalitesi |
| `ping -c 3 google.com` | İnternet erişimi |
| `nmcli dev wifi list` | Wi-Fi ağlarını tarama |
| `sudo nmcli dev wifi connect "AĞ_ADI" password "ŞİFRE"` | Wi-Fi ağına bağlanma ve hatırlama |
| `nmcli con show` | Kayıtlı ağlar |
| `sudo nmtui` | Menülü ağ ayarı |
| `sudo timedatectl set-timezone Europe/Istanbul` | Yerel saat dilimi (imaj UTC ile başlıyor) |

#### Güncelleme ve güç

| Komut | Ne yapar |
|---|---|
| `sudo apt update && sudo apt upgrade -y` | Bütün paketleri güncelleme |
| `sudo dpkg --configure -a` | Yarım kalan kurulumu tamamlama |
| `sudo reboot` | Yeniden başlatma (SSH kopar, ~1–2 dk sonra tekrar bağlanın) |
| `sudo poweroff` | Kapatma. Fişi yanıp sönen ışık durduktan sonra çekin |
| `cat /sys/class/thermal/thermal_zone*/temp` | Mili-derece cinsinden sıcaklıklar (`52000` = 52 °C) |
| `watch -n 1 cat /sys/class/thermal/thermal_zone*/temp` | Canlı sıcaklık, çıkış `Ctrl+C` |

#### Edge AI

| Komut | Ne yapar |
|---|---|
| `sudo apt install t3-gem-o1-edgeai` | Edge AI paketini kurma, ardından `sudo reboot` |
| `cat /boot/uEnv.txt` | `overlays=` satırını kontrol (paket Edge AI overlay'ini kendisi ekliyor) |
| `sudo su` ardından `source /opt/t3-edgeai-env` | Root olup Edge AI ortamını yükleme |
| `cat /sys/class/remoteproc/remoteproc*/name` | C7x ve R5F çekirdeklerini listeleme |
| `cat /sys/class/remoteproc/remoteproc*/state` | Her çekirdek için `running` / `offline` |
| `python3 -c "import onnxruntime as ort; print(ort.get_available_providers())"` | `TIDLExecutionProvider` var mı? |
| `ls /opt/model_zoo` | Derlenmiş hazır modeller |

#### Bu repodaki hız testini çalıştırmak

```bash
git clone https://github.com/sefa22/t3-gemstone-lab
cd t3-gemstone-lab/benchmarks
sudo su
source /opt/t3-edgeai-env
python3 benchmark.py /opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416
python3 benchmark.py /opt/model_zoo/ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640
python3 benchmark.py /opt/model_zoo/ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640 cpu
```

### İpuçları

- Çok satırlı komutları tek tek yapıştırın. `sudo su` sonrasında yapıştırılan bir sonraki satır şifre ekranına gidip kaybolabiliyor.
- Wi-Fi ayarlarını Ethernet, USB ya da seri konsol üzerinden değiştirin, değiştirdiğiniz Wi-Fi bağlantısının üzerinden asla.
- Kart bilgisayar yerine şarj aletinden beslenirken `192.168.7.2` adresi çalışmaz, `<kart-ip>` kullanın.

</details>
