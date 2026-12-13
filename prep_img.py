"""Salin + kecilkan gambar BAHAN -> landing/img (webp, alfa tetap)."""
import os
from PIL import Image

SRC = r"D:\roko\bahan buat web\ROKO\BAHAN"
DST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
os.makedirs(DST, exist_ok=True)
M = {  # nama baru: (berkas, sisi terpanjang)
    "logo": ("01-logo-perokok-pintar baru.png", 520),
    "gm-menang": ("Karikatur Pria Berjas Pose Kemenangan-5.png", 760),
    "gm-tunjuk": ("Karikatur Pria Berjas Menunjuk Maju-2.png", 760),
    "gm-lambai": ("Pria Berjas Melambaikan Tangan-1.png", 760),
    "gm-tertawa": ("06_tertawa.png", 760),
    "gm-chart": ("12_presentasi_chart.png", 760),
    "gm-hp": ("11_menunjuk_grafik_hp.png", 760),
    "gm-clipboard": ("04_jempol_clipboard.png", 760),
    "gm-laptop": ("03_memegang_laptop.png", 760),
    "gm-terbuka": ("01_dua_tangan_terbuka.png", 760),
    "produk": ("A_10_dua_bungkus_produk.png", 700),
    "produk-koin": ("A_01_rokok_dan_koin.png", 700),
    "ic-platform": ("03-platform-digital.png", 360),
    "ic-jaringan": ("04-jaringan-distributor.png", 360),
    "ic-ro": ("05-repeat-order.png", 360),
    "ic-kemitraan": ("06-kemitraan-peluang-usaha.png", 360),
    "ic-registrasi": ("07-registrasi-distributor.png", 360),
    "ic-referral": ("08-sistem-referral.png", 360),
    "ic-bonus": ("09-program-bonus.png", 360),
    "ic-jenjang": ("10-jenjang-kepemimpinan.png", 360),
    "ic-dplus": ("11-paket-distributor-plus.png", 360),
    "ic-laporan": ("12-laporan-komisi.png", 360),
    "ic-simulasi": ("13-simulasi-perhitungan.png", 360),
    "ic-loyalty": ("14-program-loyalty.png", 360),
    "ic-yearend": ("15-year-end-bonus.png", 360),
    "ic-target": ("16-target-kualifikasi.png", 360),
    "ic-aman": ("17-transaksi-aman-terpercaya.png", 360),
    "ic-edukasi": ("18-edukasi-ketentuan.png", 360),
    "dompet": ("A_12_dompet_uang.png", 360),
    "tarik": ("A_16_penarikan_dana.png", 360),
    "seumurhidup": ("A_14_keanggotaan_seumur_hidup.png", 360),
    "kartu": ("A_09_kartu_keanggotaan.png", 360),
    "kardus": ("A_05_paket_pengiriman.png", 360),
    "notif": ("A_13_notifikasi_pembayaran.png", 360),
}
tot = 0
for k, (f, mx) in M.items():
    im = Image.open(os.path.join(SRC, f)).convert("RGBA")
    im.thumbnail((mx, mx), Image.LANCZOS)
    out = os.path.join(DST, k + ".webp")
    im.save(out, "WEBP", quality=88, method=6)
    tot += os.path.getsize(out)
print(len(M), "gambar", round(tot / 1024), "KB")
