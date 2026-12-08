# Chat Wrapped — WhatsApp və YouTube üçün öz Wrapped-in

WhatsApp yazışmalarını və ya YouTube tarixçəni at, Spotify Wrapped kimi hekayə şəklində ilin xülasəsini gör.

🔒 **Fayl heç yerə yüklənmir.** Bütün hesablama sənin brauzerində aparılır; server yoxdur.

<p align="center"><img src="docs/home.webp" width="640" alt="Ana səhifə"></p>

## Nə göstərir

> Şəkillərdəki adlar, rəqəmlər və videolar **saxtadır** — nümayiş üçün yaradılmış sintetik məlumatdan çəkilib.

### WhatsApp

Mesaj və söz sayı, ən çox yazışdığın adamlar və qruplar, kim kimi daha çox axtarır,
cavab sürəti, ilin ən uzun söhbəti, səhər salamı, gecə sirdaşı, aylıq və saatlıq ritm, ardıcıl günlər,
ilin emojisi, səsli mesajlar, şəkillər, stikerlər.

![WhatsApp recap slaydları](docs/whatsapp.webp)
![WhatsApp recap slaydları](docs/whatsapp-2.webp)

### YouTube

Video sayı, təxmini saat, top kanallar və sənətçilər, ilin mahnıları, təkrar baxılan videolar,
ən gecə anın, axtarışlar, ardıcıl günlər.

![YouTube recap slaydları](docs/youtube.webp)

### Story kartı

Sonda yekun kartı **1080×1920 story şəkli** kimi yükləmək / paylaşmaq olar.

<p align="center"><img src="docs/cards.webp" width="520" alt="Paylaşılan story kartları"></p>

## Necə istifadə etmək

`index.html`-i brauzerdə aç və faylını at:

| Mənbə | Fayl |
|---|---|
| WhatsApp (Mac tətbiqi) | `~/Library/Group Containers/group.net.whatsapp.WhatsApp.shared/ChatStorage.sqlite` |
| YouTube | [Google Takeout](https://takeout.google.com/settings/takeout/custom/youtube) — history formatı **JSON** — alınan `.zip` |

Addım-addım təlimat səhifənin özündədir.

## Təhlükəsizdirmi? Özün yoxla

**Brauzer özü qoruyur.** `index.html`-də [Content Security Policy](https://developer.mozilla.org/docs/Web/HTTP/CSP) var:

```
default-src 'none'; script-src 'unsafe-inline' 'wasm-unsafe-eval'; style-src 'unsafe-inline';
font-src data:; img-src https://i.ytimg.com; base-uri 'none'; form-action 'none'
```

Yəni kod nə yazsa da, brauzer səhifəyə `fetch`, XHR, WebSocket, `sendBeacon`, form göndərmə və kənar skript
yükləməyə **icazə vermir**. Yeganə istisna: YouTube rejimində top videoların şəkilləri `i.ytimg.com`-dan göstərilir
(Google bu ~15 videonun ID-sini və IP-ni görür; `Referer` göndərilmir). WhatsApp rejimində **heç bir** xarici sorğu yoxdur.
Şriftlər də faylın içindədir.

| Fayl | Nədir |
|---|---|
| `src.html` | Bütün tətbiq kodu (~80 KB) — oxunaqlıdır, istənilən AI-a və ya proqramçıya verib yoxlatmaq olar |
| `vendor/` | [sql.js](https://github.com/sql-js/sql.js) 1.17.0 (dəyişdirilməyib) və `fonts/` — Inter, Space Grotesk (SIL OFL 1.1) |
| `build.py` | `src.html` + `vendor/` → `index.html` |
| `tools/fetch_fonts.py` | Şriftləri Google Fonts-dan `vendor/fonts/`-a endirən bir dəfəlik skript |
| `index.html` | Hazır tək fayl (`src.html` + sql.js + şriftlər) |
| `docs/` | README şəkilləri (sintetik məlumatla) |

1. **CSP-ni yoxla:** `index.html`-in 5-ci sətri. `connect-src` yoxdur → `default-src 'none'` bütün şəbəkə sorğularını bağlayır.
2. **Kodu oxu:** `src.html`-də `fetch`, `XMLHttpRequest`, `sendBeacon`, `WebSocket` yoxdur — istifadəçi faylı heç yerə göndərilmir.
3. **sql.js rəsmidirmi:** `vendor/` faylları npm-dəki rəsmi `sql.js@1.17.0` paketi ilə eynidir:
   ```
   sha256  d6a9cc234ef1104c49d5c3756bc5c85e312213e9d072fdcdb4523089a51d0fcd  vendor/sql-wasm.js
   sha256  6918fd54c1192011b85af0365a819411285bb5579b9ae6a7308778a1750a2765  vendor/sql-wasm.wasm
   ```
   Müqayisə: `npm pack sql.js@1.17.0` → `package/dist/` içindəki eyni adlı fayllar.
4. **index.html həqiqətən bunlardan yığılıbmı:** `python3 build.py` işlət və `git diff index.html` boş olmalıdır.
5. **Brauzerdə yoxla:** DevTools → Network açıq ikən faylı at. WhatsApp-da heç bir sorğu, YouTube-da yalnız
   `i.ytimg.com` şəkilləri (GET) görünəcək — heç bir yükləmə (upload) yoxdur.

## Məhdudiyyətlər

- WhatsApp: yalnız **Mac** tətbiqinin bazası dəstəklənir (telefon iPhone və ya Android ola bilər).
  Mac tətbiqi tarixçəni yalnız telefona bağlandığı tarixdən saxlayır.
  Windows tətbiqi və WhatsApp Web məlumatı brauzer daxilində / şifrəli saxlayır — dəstəklənmir.
- YouTube Takeout video müddətini vermir; saat **təxminidir** (baxışlar arasındakı fasilədən hesablanır).

## Qeyd

Bu layihə WhatsApp, Meta, YouTube və ya Google ilə əlaqəli deyil və onların rəsmi məhsulu deyil.

---

Made by [Alifagha Salmanov](https://www.linkedin.com/in/alifagha-salmanov/) · [MIT](LICENSE)
