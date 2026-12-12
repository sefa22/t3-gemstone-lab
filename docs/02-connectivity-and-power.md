# 02 · Connectivity and power

> 🇹🇷 **Türkçe:** Bu sayfanın Türkçesi en altta, [buraya tıklayıp](#turkce) **Türkçe** bölümünü açın.

## Ways to reach the board

| Link | How | Address |
|---|---|---|
| USB-C gadget | Board's power/console USB-C port to the PC | `ssh gemstone@192.168.7.2` |
| Ethernet | RJ45 to a router (LAN port) | DHCP address, see `ip -br a` |
| Wi-Fi | Configured in Gem Imager or with `nmcli` | DHCP address, see `ip -br a` |
| Serial console | USB-TTL adapter on header **J2** (bottom side, `TX GND RX`), 115200 baud | PuTTY / `screen` |

Check every interface in one line:

```bash
ip -br a
```

`ping -c 10 <router-ip>` tests the Wi-Fi link itself. Pinging an internet host also measures the home connection.

<p align="center">
  <img src="../images/rear-ports.jpg" width="560" alt="Rear ports: 2× USB 3.0, USB-C + USB-A, Ethernet">
</p>

### Wi-Fi antenna

Attach the 2.4/5 GHz antenna to **J19**, the u.FL connector closest to the 40-pin header. Press the connector straight down until it clicks; never twist or lever it. Without the antenna the board may still join a nearby network, but with a weak signal.

### Adding Wi-Fi networks

```bash
nmcli dev wifi list                                   # scan
sudo nmcli dev wifi connect "SSID" password "PASS"    # join and remember
nmcli con show                                        # saved networks
sudo nmtui                                            # menu-based alternative
```

Change Wi-Fi settings over Ethernet, USB or serial, not over the Wi-Fi link you are changing. Networks with a captive login page or WPA2-Enterprise need extra setup. A phone hotspot added in advance is the easy option.

### Serial console

Header **J2** on the bottom of the board is labelled `TX GND RX`. Use a **3.3 V** USB-TTL adapter, connect only GND, TX→RX and RX→TX, and **never connect the adapter's VCC/5 V pin**.

<p align="center">
  <img src="../images/board-bottom.jpg" width="560" alt="Bottom side: J2 serial header, SW2/SW3 boot switches, M.2 slot, microSD">
</p>

## Power

The board has two power inputs:

| Input | Rating | Use |
|---|---|---|
| USB-C (power/console port) | 5–9 V / 3 A, USB PD | Desktop use, light development |
| DC screw terminal (green, next to USB-C, marked +/−) | 5–12 V / 5 A | Full load: AI models, NVMe, motors, drones |

What I observed:

- A laptop's USB-C port powered the board through flashing, `apt` upgrades and package installs.
- A non-PD charger rated **5 V / 3 A** on USB-C also booted the board and ran the benchmarks.
- Without USB PD the board runs from 5 V. For sustained AI + camera + SSD load, the DC terminal is the recommended input. Check polarity before connecting.
- Don't feed USB-C and the DC terminal at the same time.

### Shutting down

```bash
sudo poweroff
```

Wait until the blinking activity LED stops (the power LED stays on while a supply is connected), then unplug.

### Temperature

```bash
cat /sys/class/thermal/thermal_zone*/temp            # millidegrees C
watch -n 1 cat /sys/class/thermal/thermal_zone*/temp # live, Ctrl+C to stop
```

During a full `apt upgrade` the board stayed at **52–54 °C** without a heatsink. There is a fan connector (**J22 FAN**) next to the SoC for later, when models run for long periods.

---

<a name="turkce"></a>

<details>
<summary><h2>🇹🇷 Türkçe (açmak için tıklayın)</h2></summary>

## 02 · Bağlantılar ve güç

### Karta ulaşmanın yolları

| Bağlantı | Nasıl | Adres |
|---|---|---|
| USB-C gadget | Kartın güç/konsol USB-C girişi bilgisayara | `ssh gemstone@192.168.7.2` |
| Ethernet | RJ45 ile modemin LAN portuna | DHCP adresi, `ip -br a` ile bakılır |
| Wi-Fi | Gem Imager'da ya da `nmcli` ile ayarlanır | DHCP adresi, `ip -br a` ile bakılır |
| Seri konsol | **J2** başlığına USB-TTL dönüştürücü (alt yüz, `TX GND RX`), 115200 baud | PuTTY / `screen` |

Bütün arayüzleri tek satırda görmek için:

```bash
ip -br a
```

`ping -c 10 <modem-ip>` Wi-Fi bağlantısının kendisini ölçer. İnternetteki bir adrese ping atmak evin internet bağlantısını da ölçüme katar.

<p align="center">
  <img src="../images/rear-ports.jpg" width="560" alt="Arka portlar: 2× USB 3.0, USB-C + USB-A, Ethernet">
</p>

#### Wi-Fi anteni

2,4/5 GHz anteni **J19**'a takın. J19, 40 pinli başlığa en yakın u.FL konnektör. Konnektörü "tık" sesi gelene kadar dik olarak aşağı bastırın, asla yana yatırmayın ya da çevirmeyin. Anten olmadan da kart yakındaki bir ağa bağlanabiliyor ama sinyal zayıf kalıyor.

#### Yeni Wi-Fi ağı eklemek

```bash
nmcli dev wifi list                                   # tarama
sudo nmcli dev wifi connect "AĞ_ADI" password "ŞİFRE" # bağlan ve hatırla
nmcli con show                                        # kayıtlı ağlar
sudo nmtui                                            # menülü alternatif
```

Wi-Fi ayarlarını, değiştirdiğiniz Wi-Fi bağlantısı üzerinden değil; Ethernet, USB ya da seri konsol üzerinden yapın. Tarayıcıda giriş sayfası açılan ağlar ve kurumsal (WPA2-Enterprise) ağlar ek ayar istiyor. En kolayı, telefonun hotspot'unu önceden karta eklemek.

#### Seri konsol

Kartın alt yüzündeki **J2** başlığında `TX GND RX` yazıyor. **3,3 V**'luk bir USB-TTL dönüştürücü kullanın. Sadece GND'yi bağlayın, TX'i RX'e ve RX'i TX'e çaprazlayın. **Dönüştürücünün VCC/5 V pinini asla bağlamayın.**

<p align="center">
  <img src="../images/board-bottom.jpg" width="560" alt="Alt yüz: J2 seri başlığı, SW2/SW3 önyükleme anahtarları, M.2 yuvası, microSD">
</p>

### Güç

Kartın iki güç girişi var:

| Giriş | Değer | Kullanım |
|---|---|---|
| USB-C (güç/konsol girişi) | 5–9 V / 3 A, USB PD | Masaüstü kullanım, hafif geliştirme |
| DC vidalı klemens (yeşil, USB-C'nin yanında, +/− işaretli) | 5–12 V / 5 A | Tam yük: yapay zekâ modelleri, NVMe, motorlar, drone |

Gözlemlerim:

- Laptopun USB-C portu kartı imaj yazma, `apt` güncellemeleri ve paket kurulumları boyunca besledi.
- **5 V / 3 A** veren, PD desteklemeyen bir şarj aleti de USB-C'den kartı açtı ve hız testlerini çalıştırdı.
- USB PD yoksa kart 5 V ile çalışıyor. Yapay zekâ, kamera ve SSD'nin birlikte uzun süre çalışacağı yükler için önerilen giriş DC klemens. Bağlamadan önce kutupları kontrol edin.
- USB-C'ye ve DC klemense aynı anda güç vermeyin.

#### Kapatma

```bash
sudo poweroff
```

Yanıp sönen aktivite ışığı durana kadar bekleyin (güç kaynağı bağlı olduğu sürece güç ışığı yanmaya devam eder), sonra fişi çekin.

#### Sıcaklık

```bash
cat /sys/class/thermal/thermal_zone*/temp            # mili-santigrat derece
watch -n 1 cat /sys/class/thermal/thermal_zone*/temp # canlı izleme, çıkış: Ctrl+C
```

Tam bir `apt upgrade` sırasında kart soğutucusuz olarak **52–54 °C**'de kaldı. Modeller uzun süre çalışacağı zaman için işlemcinin yanında bir fan konnektörü (**J22 FAN**) var.

</details>
