#!/usr/bin/env python3
import os
import subprocess
import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel,
    QTextEdit, QHBoxLayout
)
from PyQt6.QtCore import QTimer

def run(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, text=True, stderr=subprocess.STDOUT)
    except subprocess.CalledProcessError as e:
        return e.output

class DashPerformanceCenter(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dash Performance Center")
        self.resize(900, 650)

        layout = QVBoxLayout()

        self.status = QLabel("Dash Performance Center — Bazzite Optimizer")
        layout.addWidget(self.status)

        buttons = QHBoxLayout()

        profiles = [
            ("⚡ Extreme Speed", self.extreme_speed),
            ("🎮 Gaming Mode", self.gaming_mode),
            ("💼 Work Mode", self.work_mode),
            ("🧪 VM Lab Mode", self.vm_mode),
            ("🌐 Fix Wi-Fi", self.fix_wifi),
            ("🧹 Clean System", self.clean_system),
            ("📊 Health Check", self.health_check),
        ]

        for name, action in profiles:
            btn = QPushButton(name)
            btn.clicked.connect(action)
            buttons.addWidget(btn)

        layout.addLayout(buttons)

        self.output = QTextEdit()
        self.output.setReadOnly(True)
        layout.addWidget(self.output)

        self.setLayout(layout)

        self.timer = QTimer()
        self.timer.timeout.connect(self.live_status)
        self.timer.start(5000)

        self.live_status()

    def log(self, text):
        self.output.append(text)
        self.output.append("=" * 80)

    def live_status(self):
        mem = run("free -h | awk '/Mem:/ {print \"RAM Used: \"$3\" / \"$2\" | Available: \"$7}'")
        cpu = run("top -bn1 | grep 'Cpu(s)' | head -1")
        wifi = run("iw dev wlan0 link 2>/dev/null | grep -E 'SSID|signal|bitrate' || echo 'Wi-Fi: not connected'")
        self.status.setText(f"{mem.strip()}")

    def extreme_speed(self):
        self.log("Applying Extreme Speed Mode...")

        cmds = """
kwriteconfig6 --file kdeglobals --group KDE --key AnimationDurationFactor 0
kwriteconfig6 --file kwinrc --group Compositing --key AnimationSpeed 0
qdbus6 org.kde.KWin /KWin reconfigure 2>/dev/null || true
sudo tuned-adm profile latency-performance || sudo tuned-adm profile throughput-performance-bazzite || true
sudo iw dev wlan0 set power_save off || true
systemctl --user stop io.github.kolunmi.Bazaar.service 2>/dev/null || true
"""
        self.log(run(cmds))
        self.log("Extreme Speed Mode applied. Log out/in for full KDE animation effect.")

    def gaming_mode(self):
        self.log("Applying Gaming Mode...")
        cmds = """
sudo tuned-adm profile latency-performance || true
sudo iw dev wlan0 set power_save off || true
pkill -f Bazaar || true
kwriteconfig6 --file kdeglobals --group KDE --key AnimationDurationFactor 0.25
qdbus6 org.kde.KWin /KWin reconfigure 2>/dev/null || true
"""
        self.log(run(cmds))

    def work_mode(self):
        self.log("Applying Work Mode...")
        cmds = """
sudo tuned-adm profile throughput-performance-bazzite || true
kwriteconfig6 --file kdeglobals --group KDE --key AnimationDurationFactor 0.5
qdbus6 org.kde.KWin /KWin reconfigure 2>/dev/null || true
"""
        self.log(run(cmds))

    def vm_mode(self):
        self.log("Applying VM Lab Mode...")
        cmds = """
sudo tuned-adm profile throughput-performance || true
sudo systemctl enable --now libvirtd 2>/dev/null || true
sudo systemctl enable --now virtqemud 2>/dev/null || true
free -h
virsh net-list --all 2>/dev/null || true
"""
        self.log(run(cmds))

    def fix_wifi(self):
        self.log("Fixing Wi-Fi...")
        cmds = """
sudo iw dev wlan0 set power_save off || true
sudo mkdir -p /etc/NetworkManager/conf.d
echo '[connection]
wifi.powersave=2' | sudo tee /etc/NetworkManager/conf.d/99-dash-wifi-powersave.conf
sudo systemctl restart NetworkManager
sleep 5
iw dev wlan0 link || true
"""
        self.log(run(cmds))

    def clean_system(self):
        self.log("Cleaning Flatpak/Homebrew...")
        cmds = """
flatpak uninstall --unused -y || true
flatpak repair || true
brew cleanup || true
"""
        self.log(run(cmds))

    def health_check(self):
        self.log("Running Health Check...")
        cmds = """
echo '--- SYSTEM ---'
hostnamectl
echo
echo '--- MEMORY ---'
free -h
echo
echo '--- ZRAM ---'
zramctl
echo
echo '--- TOP MEMORY USERS ---'
ps aux --sort=-%mem | head -15
echo
echo '--- TOP CPU USERS ---'
ps aux --sort=-%cpu | head -15
echo
echo '--- WIFI ---'
iw dev wlan0 link || true
iw dev wlan0 get power_save || true
echo
echo '--- DISK ---'
df -h
echo
echo '--- BAZZITE ---'
rpm-ostree status
"""
        self.log(run(cmds))

app = QApplication(sys.argv)
window = DashPerformanceCenter()
window.show()
sys.exit(app.exec())
