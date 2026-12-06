"""All user-facing text, in English and Indonesian."""

from __future__ import annotations

from .generator import CharClass
from .strength import Level

LANGUAGES = {"en": "English", "id": "Indonesia"}

TEXT: dict[str, dict] = {
    "en": {
        "title": "Password Generator",
        "intro": "Random passwords from Python's secrets module. Nothing is saved.",
        "language": "Language",
        "mode": "What do you need?",
        "mode_new": "New password",
        "mode_strengthen": "Strengthen mine",
        "existing": "Your current password",
        "existing_help": "Random characters are added to the end. It is sent to the "
        "app's server to do this, so avoid a password you still use on a public deployment.",
        "length": "Password length",
        "extra_length": "Characters to add",
        "include": "Include",
        "classes": {
            CharClass.UPPERCASE: "Uppercase (A-Z)",
            CharClass.LOWERCASE: "Lowercase (a-z)",
            CharClass.DIGITS: "Numbers (0-9)",
            CharClass.SYMBOLS: "Symbols (!@#)",
        },
        "regenerate": "Generate another",
        "copy": "Copy password",
        "copied": "Copied",
        "copy_failed": "Copy blocked. Select the text instead.",
        "result": "Your password",
        "strength": "Strength",
        "bits": "about {bits} bits",
        "levels": {
            Level.VERY_WEAK: "Very weak",
            Level.WEAK: "Weak",
            Level.FAIR: "Fair",
            Level.STRONG: "Strong",
            Level.VERY_STRONG: "Very strong",
        },
        "no_class": "Turn on at least one character type to generate a password.",
        "need_existing": "Type your current password below to strengthen it.",
    },
    "id": {
        "title": "Pembuat Kata Sandi",
        "intro": "Kata sandi acak dari modul secrets milik Python. Tidak ada yang disimpan.",
        "language": "Bahasa",
        "mode": "Apa yang kamu butuhkan?",
        "mode_new": "Kata sandi baru",
        "mode_strengthen": "Perkuat milikku",
        "existing": "Kata sandi kamu saat ini",
        "existing_help": "Karakter acak ditambahkan di belakangnya. Isinya dikirim ke "
        "server aplikasi, jadi di deployment publik jangan pakai kata sandi yang masih aktif.",
        "length": "Panjang kata sandi",
        "extra_length": "Jumlah karakter tambahan",
        "include": "Sertakan",
        "classes": {
            CharClass.UPPERCASE: "Huruf besar (A-Z)",
            CharClass.LOWERCASE: "Huruf kecil (a-z)",
            CharClass.DIGITS: "Angka (0-9)",
            CharClass.SYMBOLS: "Simbol (!@#)",
        },
        "regenerate": "Buat ulang",
        "copy": "Salin kata sandi",
        "copied": "Tersalin",
        "copy_failed": "Penyalinan diblokir. Blok teksnya secara manual.",
        "result": "Kata sandi kamu",
        "strength": "Kekuatan",
        "bits": "sekitar {bits} bit",
        "levels": {
            Level.VERY_WEAK: "Sangat lemah",
            Level.WEAK: "Lemah",
            Level.FAIR: "Cukup",
            Level.STRONG: "Kuat",
            Level.VERY_STRONG: "Sangat kuat",
        },
        "no_class": "Aktifkan minimal satu jenis karakter untuk membuat kata sandi.",
        "need_existing": "Ketik kata sandi kamu di bawah untuk memperkuatnya.",
    },
}
