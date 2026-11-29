💻 Instalasi Berdasarkan Platform

1. Windows (CMD)

Pastikan Python dan Git sudah terpasang.

Buka CMD, lalu jalankan:

git clone https://github.com/RendzzXs/smsbomv.git
cd smsbomv
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
py main.py

2. Windows (PowerShell)

git clone https://github.com/RendzzXs/smsbomv.git
Set-Location smsbomv
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py

3. Ubuntu / Debian / VPS

sudo apt update
sudo apt install -y git python3 python3-pip python3-venv
git clone https://github.com/RendzzXs/smsbomv.git
cd smsbomv
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
python main.py

4. Termux (Android)

pkg update && pkg upgrade -y
pkg install git python -y
git clone https://github.com/RendzzXs/smsbomv.git
cd smsbomv
pip install -r requirements.txt
python main.py

5. Fedora / RHEL

sudo dnf install -y git python3 python3-pip
git clone https://github.com/RendzzXs/smsbomv.git
cd smsbomv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py

6. Arch Linux

sudo pacman -Syu --needed git python python-pip
git clone https://github.com/RendzzXs/smsbomv.git
cd smsbomv
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py

⸻

⚠️ Catatan Instalasi

* Pastikan Python dapat dijalankan melalui terminal.
* Gunakan virtual environment pada Linux/VPS.
* Periksa requirements.txt jika ada dependency yang gagal dipasang.
* Gunakan endpoint simulasi atau API milik sendiri untuk pengujian.
* Jangan mengirim permintaan OTP massal ke layanan pihak ketiga.

🌩️ RenClouds

Build • Test • Improve

Developed by Rendzz Official.

https://files.catbox.moe/8tms07.jpeg
