#!/usr/bin/env python3
# main.py - RenClouds OTP Tool

import sys
import time
import os
import math
import threading
import shutil
from colorama import Fore, Style, init

from main_engine import run_single_round, run_infinite_loop

init(autoreset=True)

VERSION = "1.0.0"
TOOLS_NAME = "RenClouds"

exec_data = {
    'target': '',
    'threads': 5,
    'total_api': 24,
    'status': 'Initializing...',
    'progress': 0,
    'sent': 0,
    'success': 0,
    'failed': 0,
    'last_log': 'Starting...'
}

W = 58  # lebar panel

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def rgb_color(tick, offset=0):
    r = int((math.sin(tick * 0.5 + offset) + 1) * 127)
    g = int((math.sin(tick * 0.5 + offset + 2) + 1) * 127)
    b = int((math.sin(tick * 0.5 + offset + 4) + 1) * 127)
    return f"\033[38;2;{r};{g};{b}m"

def gradient_text(text, tick, offset=0):
    out = ""
    for i, ch in enumerate(text):
        out += f"{rgb_color(tick, offset + i * 0.1)}{ch}{Style.RESET_ALL}"
    return out

def line(char='─'):
    return Fore.CYAN + char * W + Style.RESET_ALL

def panel_top():
    print(Fore.CYAN + '┌' + '─' * W + '┐' + Style.RESET_ALL)

def panel_bottom():
    print(Fore.CYAN + '└' + '─' * W + '┘' + Style.RESET_ALL)

def panel_mid():
    print(Fore.CYAN + '├' + '─' * W + '┤' + Style.RESET_ALL)

def row(text, color=Fore.WHITE, raw_len=None):
    """Cetak baris dalam panel dengan padding bersih."""
    # hitung panjang visual (tanpa escape)
    import re
    plain = re.sub(r'\x1b\[[0-9;]*m', '', text)
    pad = W - 2 - len(plain)
    if pad < 0:
        pad = 0
    print(f"{Fore.CYAN}│{Style.RESET_ALL} {text}{' ' * pad} {Fore.CYAN}│{Style.RESET_ALL}")

def banner(tick=0):
    title = gradient_text("RenClouds", tick)
    sub = "OTP Multi-API Tool"
    clear_screen()
    panel_top()
    row(f"{Style.BRIGHT}{title}{Style.RESET_ALL}")
    row(f"{Fore.WHITE}{sub}{Style.RESET_ALL}")
    panel_mid()
    row(f"{Fore.GREEN}API{Style.RESET_ALL} : 24   "
        f"{Fore.GREEN}Ver{Style.RESET_ALL} : {VERSION}   "
        f"{Fore.GREEN}Dev{Style.RESET_ALL} : Ren")
    panel_bottom()

def prompt_target():
    banner()
    print()
    print(f"{Fore.CYAN}  Masukkan nomor target (contoh: 08xxxxxxxxxx){Style.RESET_ALL}")
    sys.stdout.write(f"{Fore.GREEN}  ➜  {Style.RESET_ALL}")
    sys.stdout.flush()
    target = input().strip()
    return target

def choose_mode():
    banner()
    print()
    panel_top()
    row(f"{Fore.WHITE}Pilih mode eksekusi:{Style.RESET_ALL}")
    panel_mid()
    row(f"{Fore.GREEN}[1]{Style.RESET_ALL} Single Round  — kirim sekali ke semua API")
    row(f"{Fore.GREEN}[2]{Style.RESET_ALL} Infinite Loop — kirim berulang dengan jeda")
    row(f"{Fore.GREEN}[3]{Style.RESET_ALL} Keluar")
    panel_bottom()
    print()
    sys.stdout.write(f"{Fore.GREEN}  ➜  Pilih (1/2/3): {Style.RESET_ALL}")
    sys.stdout.flush()
    return input().strip()

def show_execution_table(data, tick=0):
    clear_screen()
    banner(tick)
    print()
    panel_top()
    row(f"{Style.BRIGHT}{Fore.WHITE}EKSEKUSI OTP{Style.RESET_ALL}")
    panel_mid()
    row(f"{Fore.GREEN}Target    {Style.RESET_ALL}: {Fore.YELLOW}{data.get('target','N/A')}{Style.RESET_ALL}")
    row(f"{Fore.GREEN}Thread    {Style.RESET_ALL}: {Fore.YELLOW}{data.get('threads',5)}{Style.RESET_ALL}")
    row(f"{Fore.GREEN}API Total {Style.RESET_ALL}: {Fore.YELLOW}{data.get('total_api',24)}{Style.RESET_ALL}")
    row(f"{Fore.GREEN}Status    {Style.RESET_ALL}: {Fore.CYAN}{data.get('status','Running...')}{Style.RESET_ALL}")
    panel_mid()
    # progress bar
    progress = data.get('progress', 0)
    bar_len = 28
    filled = int(bar_len * progress / 100)
    bar = "█" * filled + "░" * (bar_len - filled)
    row(f"{Fore.GREEN}Progress  {Style.RESET_ALL}: [{bar}] {progress}%")
    panel_mid()
    sent = data.get('sent', 0)
    success = data.get('success', 0)
    failed = data.get('failed', 0)
    row(f"{Fore.GREEN}Sent{Style.RESET_ALL} {sent:>3}   "
        f"{Fore.GREEN}OK{Style.RESET_ALL} {success:>3}   "
        f"{Fore.RED}Fail{Style.RESET_ALL} {failed:>3}")
    last = data.get('last_log', '')[:40]
    color = Fore.WHITE
    low = last.lower()
    if 'success' in low: color = Fore.GREEN
    elif 'fail' in low or 'error' in low: color = Fore.RED
    elif 'limit' in low or 'block' in low: color = Fore.YELLOW
    row(f"{Fore.GREEN}Log{Style.RESET_ALL} : {color}{last}{Style.RESET_ALL}")
    panel_bottom()

def update_exec_data(name, status, detail=""):
    global exec_data
    exec_data['last_log'] = f"{name}: {status} {detail}"
    if status in ("SUCCESS",):
        exec_data['success'] += 1
    elif status in ("FAIL", "ERROR", "TIMEOUT"):
        exec_data['failed'] += 1
    exec_data['sent'] += 1
    total = exec_data.get('total_api', 24)
    exec_data['progress'] = min(100, int(exec_data['sent'] / total * 100))

def run_with_ui(engine_func, target, threads=5):
    global exec_data
    exec_data.update({
        'target': target, 'threads': threads, 'total_api': 24,
        'status': 'Running...', 'progress': 0, 'sent': 0,
        'success': 0, 'failed': 0, 'last_log': 'Initializing...'
    })
    stop = False

    def ui_loop():
        tick = 0
        while not stop:
            tick += 0.1
            show_execution_table(exec_data, tick)
            time.sleep(0.15)

    t = threading.Thread(target=ui_loop, daemon=True)
    t.start()
    try:
        if engine_func == run_single_round:
            result = run_single_round(threads=threads, target=target, callback=update_exec_data)
        else:
            result = run_infinite_loop(target=target, callback=update_exec_data)
        exec_data['status'] = 'Completed' if result else 'Failed'
        exec_data['progress'] = 100
        time.sleep(1)
        return result
    except KeyboardInterrupt:
        exec_data['status'] = 'Stopped'
        raise
    finally:
        stop = True
        time.sleep(0.3)

def main():
    try:
        # 1) minta target otomatis
        while True:
            target = prompt_target()
            if target:
                break
            print(f"{Fore.RED}  Nomor tidak boleh kosong!{Style.RESET_ALL}")
            time.sleep(1)

        # 2) pilih mode
        while True:
            mode = choose_mode()
            if mode in ('1', '2', '3'):
                break
            print(f"{Fore.RED}  Pilihan tidak valid!{Style.RESET_ALL}")
            time.sleep(1)

        if mode == '3':
            clear_screen()
            print(f"{Fore.CYAN}Keluar...{Style.RESET_ALL}")
            time.sleep(0.4)
            print(f"{Fore.GREEN}Sampai jumpa! 👋{Style.RESET_ALL}")
            sys.exit(0)

        engine = run_single_round if mode == '1' else run_infinite_loop
        clear_screen()
        print(f"{Fore.CYAN}  Memulai {('Single Round' if mode=='1' else 'Infinite Loop')}...{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}  Tekan CTRL+C untuk berhenti{Style.RESET_ALL}")
        time.sleep(0.8)

        try:
            run_with_ui(engine, target, threads=5)
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}  Dihentikan oleh user{Style.RESET_ALL}")

        print(f"\n{Fore.GREEN}  Selesai. Tekan Enter untuk keluar...{Style.RESET_ALL}")
        input()
        sys.exit(0)

    except KeyboardInterrupt:
        print(f"\n{Fore.CYAN}Keluar...{Style.RESET_ALL}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Fore.RED}Error: {e}{Style.RESET_ALL}")
        sys.exit(1)

if __name__ == "__main__":
    main()
