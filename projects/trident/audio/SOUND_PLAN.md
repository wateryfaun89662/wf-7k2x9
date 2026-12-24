# SOUND_PLAN — trident (S6, minecraft-story)

VO terkunci: suara nomor 7, 42,00 dtk. Arah suara dari kartu STORYBOARD.md.

## Peta musik
Draft tes ini tanpa musik: sumber musik CC0 tidak ada di VM dan sound-designer
tidak mengunduh dari internet. VO + SFX Minecraft saja. Musik diputuskan Danil
sebelum final bila tes dilanjut.

## Sumber SFX
audio/mc_sfx/ — sound Minecraft 1.21.4 server resmi Mojang (lihat SOURCE.md di folder itu).
item_trident_throw*, item_trident_pierce*, item_trident_return*,
item_trident_ground_impact*, damage_hit*, dig_stone*, random_pop, random_fizz.

## Cues
| at | sound | dB | opts | what |
|---|---|---|---|---|
| 01@lempar | item_trident_throw* | -20 | whoosh | 01 whoosh lemparan |
| 02@keluar | random_fizz | -24 | hit | 02 poof disconnect |
| 03@menghantam | item_trident_pierce* | -18 | hit | 03 thunk hantaman |
| 03@menghantam | damage_hit* | -22 | hit | 03 hurt Steve |
| 03@terbang | item_trident_return* | -22 | whoosh | 03 whoosh balik |
| 04@masuk | random_pop | -26 | hit | 04 tangkap item pelan |
| 05 | - |  |  | 05 hening: trident diam di kaki |
| 06 | - |  |  | 06 tanpa SFX, pertanyaan menggantung |
| 07@tick, 07@tick+14, 07@tick+30 | dig_stone* | -34~-32 | hit | 07 tick melambat |
| 08@lempar | item_trident_throw* | -20 | whoosh sp=.7 | 08 whoosh slow-mo |
| 08@disconnect | random_fizz | -24 | hit | 08 poof disconnect |
| 09@kena | item_trident_pierce* | -16 | hit | 09 kena, HP turun |
| 09@kena | damage_hit* | -20 | hit | 09 hurt Steve |
| 10@jatuh | item_trident_ground_impact* | -20 | hit | 10 denting jatuh ke batu |
| 11 | - |  |  | 11 hening menunggu |
| 12:36 | random_fizz | -24 | hit | 12 poof login (kata login f1158) |
| 13@muncul | random_pop | -20 | hit | 13 pop item muncul di inventory |
| 13@muncul | item_trident_return* | -26 | whoosh | 13 nada penutup return |

Cakupan: 01-13; tanpa cue: 05, 06, 11 (diam disengaja, ditulis sebagai cue).
