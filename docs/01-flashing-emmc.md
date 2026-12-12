# 01 · Flashing the OS to eMMC over USB DFU

> 🇹🇷 **Türkçe:** Bu sayfanın Türkçesi en altta, [buraya tıklayıp](#turkce) **Türkçe** bölümünü açın.

The board has 32 GB of on-board eMMC, so no microSD card is needed. The OS can be written to eMMC directly from a PC over USB-C, using the board's USB DFU boot mode.

## What you need

- A PC with **T3 Gemstone Image Writer** (Gem Imager) installed: <https://t3gemstone.org/tr/software>
  - On Windows, keep the *DFU driver (USB flashing)* option selected during install. Run the program normally, not as administrator.
- A USB-C cable that carries **data** (not a charge-only cable)

## Boot-mode switches

The boot mode is set by two 8-position DIP switches, **SW2** (left) and **SW3** (right), on the **bottom** of the board, labelled `BOOT MODE 0-15`. With the `ON` label at the top and the numbers 1–8 at the bottom, a lever pushed **up (towards ON) is ON**.

<p align="center">
  <img src="../images/boot-switches-sw2-sw3.jpg" width="640" alt="SW2 and SW3 boot-mode switches on the bottom of the board">
</p>

| Mode | SW2 ON | SW2 OFF | SW3 |
|---|---|---|---|
| **USB DFU** (write image) | 1, 2, 5, 7 | 3, 4, 6, 8 | all OFF |
| **eMMC** (normal boot) | 1, 2, 4, 7 | 3, 5, 6, 8 | all OFF |

Going from DFU to eMMC only changes two levers on SW2: **5 down, 4 up**.

> ⚠️ **Always power the board off completely before changing the switches.** Switching into DFU mode while the board is running can corrupt the eMMC.

Gem Imager shows the required positions itself:

| DFU | eMMC |
|---|---|
| <img src="../images/imager-dfu-switches.png" width="380" alt="Gem Imager DFU switch positions"> | <img src="../images/imager-emmc-switches.png" width="380" alt="Gem Imager eMMC switch positions"> |

## Steps

1. Power the board off and unplug everything.
2. Set SW2/SW3 to **USB DFU**. A toothpick works well; avoid metal tools.
3. Connect the board's **power/console USB-C port** (the side connector next to the green screw terminal) to the PC. The PC's USB-C port supplies enough power for flashing.
4. In Gem Imager:
   - **Device:** `T3-GEM-O1`
   - **OS:** `T3 Gemstone OS (Desktop)` for a first setup (VNC desktop available), or `Minimal` for headless use
   - **Storage:** `DFU Mode (eMMC)`, then confirm the switch dialog
5. Customisation (all required fields must be filled or **Save** does nothing):
   - **General:** user password, optional Wi-Fi SSID/password, country `TR`
   - **Services:** enable **SSH** (password auth) and, if wanted, **VNC**. VNC needs its own password.
   - **Hardware modules:** keep **Storage**, **Ethernet** and **Serial port** gadgets enabled. The Ethernet gadget gives the board `192.168.7.2` over USB.
6. Start the write and wait for *DFU programming completed successfully*. Repeated USB connect/disconnect sounds on the PC during the process are normal. Don't unplug the cable, and don't format the disk that Windows may show.
7. Unplug, set the switches to **eMMC**, plug back in. The first boot takes a minute or two.
8. Connect: `ssh gemstone@192.168.7.2`

<p align="center">
  <img src="../images/board-top-powered.jpg" width="420" alt="Board booted from eMMC">
</p>

---

<a name="turkce"></a>

<details>
<summary><h2>🇹🇷 Türkçe (açmak için tıklayın)</h2></summary>

## 01 · İşletim sistemini USB DFU ile eMMC'ye yazmak

Kartın üstünde 32 GB eMMC bellek var, bu yüzden microSD karta gerek yok. İşletim sistemi, kartın USB DFU önyükleme modu kullanılarak bilgisayardan USB-C ile doğrudan eMMC'ye yazılabiliyor.

### Gerekenler

- **T3 Gemstone Image Writer** (Gem Imager) kurulu bir bilgisayar: <https://t3gemstone.org/tr/software>
  - Windows'ta kurulum sırasında *DFU driver (USB flashing)* seçeneği işaretli kalsın. Programı yönetici olarak değil, normal şekilde çalıştırın.
- **Veri taşıyan** bir USB-C kablo (sadece şarj eden kablo olmaz)

### Önyükleme modu anahtarları

Önyükleme modu, kartın **alt yüzündeki** `BOOT MODE 0-15` yazılı iki adet 8'li DIP anahtarla seçiliyor: solda **SW2**, sağda **SW3**. `ON` yazısı üstte, 1–8 rakamları altta olacak şekilde bakıldığında, **yukarı (ON yazısına doğru) itilen kol ON** demek.

<p align="center">
  <img src="../images/boot-switches-sw2-sw3.jpg" width="640" alt="Kartın alt yüzündeki SW2 ve SW3 önyükleme anahtarları">
</p>

| Mod | SW2 ON | SW2 OFF | SW3 |
|---|---|---|---|
| **USB DFU** (imaj yazma) | 1, 2, 5, 7 | 3, 4, 6, 8 | hepsi OFF |
| **eMMC** (normal açılış) | 1, 2, 4, 7 | 3, 5, 6, 8 | hepsi OFF |

DFU'dan eMMC'ye geçerken SW2'de sadece iki kol değişiyor: **5 aşağı, 4 yukarı**.

> ⚠️ **Anahtarları değiştirmeden önce kartın gücünü mutlaka tamamen kesin.** Kart çalışırken DFU moduna geçmek eMMC'yi bozabilir.

Gerekli konumları Gem Imager da kendisi gösteriyor:

| DFU | eMMC |
|---|---|
| <img src="../images/imager-dfu-switches.png" width="380" alt="Gem Imager DFU anahtar konumları"> | <img src="../images/imager-emmc-switches.png" width="380" alt="Gem Imager eMMC anahtar konumları"> |

### Adımlar

1. Kartın gücünü kesin, bütün kabloları çıkarın.
2. SW2/SW3'ü **USB DFU** konumuna getirin. Kürdan işinizi görür, metal alet kullanmayın.
3. Kartın **güç/konsol USB-C girişini** (yan taraftaki, yeşil vidalı klemensin yanındaki giriş) bilgisayara bağlayın. Yazma işlemi için bilgisayarın USB-C portunun verdiği güç yetiyor.
4. Gem Imager'da:
   - **Cihaz:** `T3-GEM-O1`
   - **İşletim sistemi:** İlk kurulum için `T3 Gemstone OS (Desktop)` (VNC masaüstü var), ekransız kullanım için `Minimal`
   - **Depolama:** `DFU Mode (eMMC)`, ardından anahtar penceresini onaylayın
5. Özelleştirme (zorunlu alanların hepsi dolmazsa **Kaydet** çalışmıyor):
   - **Genel:** Kullanıcı şifresi, isteğe bağlı Wi-Fi adı ve şifresi, ülke `TR`
   - **Hizmetler:** **SSH**'ı (şifre doğrulamalı) ve istenirse **VNC**'yi açın. VNC ayrı bir şifre istiyor.
   - **Donanım modülleri:** **Depolama**, **Ethernet** ve **Seri port** gadget'ları açık kalsın. Ethernet gadget'ı karta USB üzerinden `192.168.7.2` adresini veriyor.
6. Yazmayı başlatın, *DFU programlama başarıyla tamamlandı* mesajını bekleyin. İşlem sırasında bilgisayardan tekrar tekrar USB tak-çıkar sesi gelmesi normal. Kabloyu çekmeyin, Windows'un gösterebileceği diski biçimlendirmeyin.
7. Kabloyu çıkarın, anahtarları **eMMC** konumuna getirin, kabloyu tekrar takın. İlk açılış bir iki dakika sürüyor.
8. Bağlanın: `ssh gemstone@192.168.7.2`

<p align="center">
  <img src="../images/board-top-powered.jpg" width="420" alt="eMMC'den açılmış kart">
</p>

</details>
