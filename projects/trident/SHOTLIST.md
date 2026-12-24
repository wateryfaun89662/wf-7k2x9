# SHOTLIST — trident (minecraft-story, S3 isi saja)

## World W0 — satu arena tes bersama
Arena rumput datar terbuka, jalur batu lurus di tengah menghubungkan dua pad.
Zona/anchor: `l_pad` (pad pelempar, ujung selatan jalur), `steve_pad` (pad target,
ujung utara jalur, 12 blok dari `l_pad`), `lane` (jalur batu di antara keduanya),
`mid_air` (titik tengah jalur setinggi dada), `steve_feet` (tanah tepat di kaki
Steve), `arena_wide` (seluruh arena + pagar kayu rendah + pohon latar).
Arah depan: jalur membentang selatan–utara (kedalaman frame); L di depan menghadap utara ke Steve, Steve
menghadap selatan ke L. Kamera selalu dari sisi tenggara jalur kecuali disebut lain.
Stages: satu stage saja `arena` (tidak ada varian blok per tahap; yang berubah
hanya posisi trident, kehadiran L, dan angka HP).

## Cast
l, steve (CAST.md).

## Shots
| id | beat | a-b (n f) | cues | where | trans | picture | cast | build |
|---|---|---|---|---|---|---|---|---|
| 01 | B01 | 0-103 (104 f) | @lempar(14) @Loyalty(36) @player(57) | `arena_wide` `l_pad` `steve_pad` | HC | L melempar trident ke arah Steve di seberang jalur; trident meluncur miring mengikuti arah terbang | l, steve | EXISTS held trident + prop trident terbang (rot) |
| 02 | B01 | 104-198 (95 f) | @keluar(104) @balik(164) @mana?(178) | `l_pad` `mid_air` | HC | L hilang (poof) saat trident masih di udara; trident menggantung lalu turun pelan di tengah jalur, Steve menatapnya | steve | EXISTS poof + prop trident |
| 03 | B02 | 199-340 (142 f) | @menghantam(247) @terbang(307) @balik(316) | `lane` `steve_pad` | HC | Aturan normal: L ada lagi, trident menghantam Steve lalu berbalik terbang sendiri ke arah L | l, steve | EXISTS prop trident + hurt |
| 04 | B02 | 341-421 (81 f) | @masuk(346) @tangan(370) @melemparnya.(392) | `l_pad` | HC | Trident masuk lagi ke tangan L; L memegangnya tegak, mengangguk | l | EXISTS held trident |
| 05 | B03 | 422-542 (121 f) | @hilang,(466) @berhenti(506) @mana?(520) | `l_pad` `steve_feet` | HC | Pad L kosong; trident tergeletak miring di kaki Steve, tidak bergerak | steve | EXISTS prop trident |
| 06 | B03 | 543-640 (98 f) | @lemparannya(561) @membunuh(597) @targetnya?(609) | `steve_pad` | HC | Steve dekat: masih hidup, menggeleng, menatap trident di kakinya | steve | EXISTS acts headShake |
| 07 | B04 | 641-748 (108 f) | @dua(682) @akun,(688) @tick(725) | `arena_wide` `l_pad` `steve_pad` | HC | Setup tes dari atas: dua pad, dua akun berhadapan, gerak melambat (tick pelan) | l, steve | EXISTS |
| 08 | B04 | 749-843 (95 f) | @lempar(749) @disconnect.(829) | `lane` `l_pad` | HC | Lemparan slow-mo; L disconnect (poof) sebelum trident sampai | steve | EXISTS poof + prop trident |
| 09 | B05 | 844-974 (131 f) | @kena,(868) @HP(886) @20(926) @12,(945) | `steve_pad` | HC | Trident kena Steve; angka HP turun 20 ke 12 | steve | EXISTS hud counter + hurt |
| 10 | B05 | 975-1032 (58 f) | @jatuh(994) @kaki(1010) @target(1016) | `steve_feet` | HC | Trident jatuh tergeletak miring di kaki Steve | steve | EXISTS prop trident |
| 11 | B05 | 1033-1121 (89 f) | @diam(1038) @login(1089) | `steve_feet` `l_pad` | SD | Trident diam di kaki Steve; pad L kosong di latar; waktu berjalan | steve | EXISTS |
| 12 | B05 | 1122-1180 (59 f) | @ternyata(1124) @login,(1158) | `l_pad` `steve_pad` | HC | L login lagi (poof muncul) di pad-nya; Steve menoleh kaget | l, steve | EXISTS poof + doubleTake |
| 13 | B05 | 1181-1259 (79 f) | @langsung(1196) @muncul(1207) @inventory-ku.(1234) | `l_pad` `steve_feet` | HC | Trident hilang dari kaki Steve, muncul di tangan L; L mengangkatnya, tahan sampai akhir | l, steve | EXISTS held trident |

## New build items
Tidak ada BUILD baru. Semua EXISTS: held item trident, prop item sprite dengan
rot (orientasi mengikuti arah terbang), act throw/poof/hurt/headShake/doubleTake,
hud counter untuk HP.
