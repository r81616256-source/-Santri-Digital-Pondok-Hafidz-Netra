#!/usr/bin/env python3
"""
Generator Paket Audio Materi Pondok Hafidz Netra v8.0 (Suara Media Teknologi)
- Mengunduh audio MANUSIA ASLI untuk Hisnul Muslim (hisnmuslim.com) & 28 Huruf Hijaiyah (awahids/belajar-ngaji MIT).
- Menghasilkan MP3 narator studio bahasa Indonesia (id-ID-GadisNeural / id-ID-ArdiNeural)
  untuk rutinitas pagi-malam dan 5 Bab Kelas Makharijul Huruf.
"""

import asyncio
import os
import urllib.request
import edge_tts

OUT_DIR = "dist_materi"
os.makedirs(OUT_DIR, exist_ok=True)

VOICE_USTADZAH = "id-ID-GadisNeural"
VOICE_USTADZ = "id-ID-ArdiNeural"

ID_NARRATOR_SCRIPTS = [
    ("doa_pagi_pembuka.mp3", VOICE_USTADZ,
     "Assalamu'alaikum warahmatullahi wabarakatuh. Mari kita awali pagi dengan Dzikir Pagi suara Qari asli dan Doa Majelis Pondok Hafidz Netra."),
    ("doa_pagi_arwah.mp3", VOICE_USTADZ,
     "Ya Allah, ampunilah dosa kedua orang tua kami, guru-guru kami, dan seluruh almarhum serta almarhumah yang tercatat di Majelis Doa Pondok."),
    ("doa_pagi_penutup.mp3", VOICE_USTADZ,
     "Ya Allah, mudahkanlah hafalan Al-Qur'an kami hari ini, jadikan ilmu kami berkah dan bermanfaat. Aamiin ya Rabbal Alamiin."),
    ("kelas_babak2.mp3", VOICE_USTADZAH,
     "Sekarang kita masuk Babak Dua: pengecekan PR dan muraja'ah kemarin. Tuntaskan PR terlebih dahulu dengan jujur sebelum melangkah ke materi baru."),
    ("kelas_idad_iqra.mp3", VOICE_USTADZAH,
     "Selamat datang di Kelas I'dad dan Makharijul Huruf. Dengarkan pelafalan manusia asli dengan tenang lalu tirukan perlahan."),
    ("salam_penutup.mp3", VOICE_USTADZAH,
     "Alhamdulillahi rabbil 'alamin. Sesi kelas hari ini telah selesai dengan tertib. Jaga wudhu, jaga adab kepada orang tua, dan tetap istiqamah muraja'ah."),
    ("makhraj_jauf.mp3", VOICE_USTADZAH,
     "Bab Satu Makharijul Huruf: Al-Jauf, yaitu rongga mulut dan tenggorokan untuk huruf Mad Alif, Wau, dan Ya. Alirkan bunyi panjang dua harakat secara lapang tanpa sengau hidung."),
    ("makhraj_halq.mp3", VOICE_USTADZAH,
     "Bab Dua Makharijul Huruf: Al-Halq atau tenggorokan tiga tingkat. Pangkal tenggorokan untuk Hamzah dan Ha besar, tengah tenggorokan untuk Ain dan Ha bersih, serta ujung tenggorokan untuk Ghain dan Kha."),
    ("makhraj_lisan.mp3", VOICE_USTADZAH,
     "Bab Tiga Makharijul Huruf: Al-Lisan atau lidah. Perhatikan perbedaan pangkal lidah pada Qaf dan Kaf, tepi lidah pada Dhad, serta ujung lidah pada pasangan huruf mirip seperti Tsa, Dzal, Zha, Sin, dan Shad."),
    ("makhraj_syafatan.mp3", VOICE_USTADZAH,
     "Bab Empat Makharijul Huruf: Asy-Syafatan atau dua bibir. Tempelkan ujung gigi seri atas ke perut bibir bawah untuk Fa, rapatkan kedua bibir untuk Ba dan Mim, serta monyongkan bibir untuk Wau."),
    ("makhraj_khaisyum.mp3", VOICE_USTADZAH,
     "Bab Lima Makharijul Huruf: Al-Khaisyum atau rongga hidung. Rasakan getaran halus di pangkal hidung selama dua harakat pada bunyi dengung Ghunnah Nun dan Mim bertasydid."),
]

HIJAIYAH_BASE = "https://raw.githubusercontent.com/awahids/belajar-ngaji/master/audio/hijaiyah/"
HIJAIYAH_FILES = [
    ("hijaiyah_01_alif.mp3", "alif.mp3"),
    ("hijaiyah_02_ba.mp3", "ba.mp3"),
    ("hijaiyah_03_ta.mp3", "ta.mp3"),
    ("hijaiyah_04_tsa.mp3", "tsa.mp3"),
    ("hijaiyah_05_jim.mp3", "jim.mp3"),
    ("hijaiyah_06_ha.mp3", "ha.mp3"),
    ("hijaiyah_07_kha.mp3", "kho.mp3"),
    ("hijaiyah_08_dal.mp3", "dal.mp3"),
    ("hijaiyah_09_dzal.mp3", "dzal.mp3"),
    ("hijaiyah_10_ra.mp3", "ro.mp3"),
    ("hijaiyah_11_zay.mp3", "zai.mp3"),
    ("hijaiyah_12_sin.mp3", "sin.mp3"),
    ("hijaiyah_13_syin.mp3", "syin.mp3"),
    ("hijaiyah_14_shad.mp3", "shod.mp3"),
    ("hijaiyah_15_dhad.mp3", "dhod.mp3"),
    ("hijaiyah_16_tha.mp3", "tho.mp3"),
    ("hijaiyah_17_zha.mp3", "zho.mp3"),
    ("hijaiyah_18_ain.mp3", "ain.mp3"),
    ("hijaiyah_19_ghain.mp3", "ghoin.mp3"),
    ("hijaiyah_20_fa.mp3", "fa.mp3"),
    ("hijaiyah_21_qaf.mp3", "qof.mp3"),
    ("hijaiyah_22_kaf.mp3", "kaf.mp3"),
    ("hijaiyah_23_lam.mp3", "lam.mp3"),
    ("hijaiyah_24_mim.mp3", "mim.mp3"),
    ("hijaiyah_25_nun.mp3", "nun.mp3"),
    ("hijaiyah_26_waw.mp3", "wawu.mp3"),
    ("hijaiyah_27_haa.mp3", "haa.mp3"),
    ("hijaiyah_28_ya.mp3", "ya.mp3"),
]

HISNUL_BASE = "https://www.hisnmuslim.com/audio/ar/"
HISNUL_FILES = [
    ("dzikir_pagi_arab_1.mp3", "75.mp3"),
    ("dzikir_pagi_arab_2.mp3", "76.mp3"),
    ("dzikir_pagi_arab_3.mp3", "91.mp3"),
    ("hisnul_human_1.mp3", "1.mp3"),
    ("hisnul_human_2.mp3", "2.mp3"),
    ("hisnul_human_3.mp3", "10.mp3"),
    ("hisnul_human_4.mp3", "11.mp3"),
    ("hisnul_human_5.mp3", "14.mp3"),
    ("hisnul_human_6.mp3", "15.mp3"),
    ("hisnul_human_7.mp3", "69.mp3"),
    ("hisnul_human_8.mp3", "70.mp3"),
    ("hisnul_human_9.mp3", "75.mp3"),
    ("hisnul_human_10.mp3", "76.mp3"),
    ("hisnul_human_11.mp3", "17.mp3"),
    ("hisnul_human_12.mp3", "18.mp3"),
]


def download_human_mp3(url: str, out_name: str) -> bool:
    dest = os.path.join(OUT_DIR, out_name)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "PondokHafidzNetra/8.0"})
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = resp.read()
        if len(data) > 2048:
            with open(dest, "wb") as f:
                f.write(data)
            print(f"[HUMAN OK] {out_name} ({len(data)} bytes)")
            return True
    except Exception as e:
        print(f"[HUMAN SKIP] {out_name} <- {url}: {e}")
    return False


async def generate_studio_mp3(out_name: str, voice: str, text: str):
    dest = os.path.join(OUT_DIR, out_name)
    comm = edge_tts.Communicate(text, voice)
    await comm.save(dest)
    print(f"[STUDIO OK] {out_name}")


async def main():
    for fname, voice, text in ID_NARRATOR_SCRIPTS:
        await generate_studio_mp3(fname, voice, text)

    for out_name, src_file in HIJAIYAH_FILES:
        download_human_mp3(HIJAIYAH_BASE + src_file, out_name)

    for out_name, src_file in HISNUL_FILES:
        download_human_mp3(HISNUL_BASE + src_file, out_name)

    print("Selesai membuat paket audio materi v8.0 di folder:", OUT_DIR)


if __name__ == "__main__":
    asyncio.run(main())
