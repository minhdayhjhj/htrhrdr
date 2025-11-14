import sys
import requests
import threading
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QTableWidget,
    QTableWidgetItem, QFileDialog, QLabel, QProgressBar, QMessageBox
)
from PyQt5.QtCore import Qt

proxy_sources = [
    # 20 nguồn cũ
    "https://api.proxyscrape.com/?request=displayproxies&proxytype=http",
    "https://api.proxyscrape.com/?request=displayproxies&proxytype=https",
    "https://api.proxyscrape.com/?request=displayproxies&proxytype=socks4",
    "https://api.proxyscrape.com/?request=displayproxies&proxytype=socks5",
    "https://www.proxy-list.download/api/v1/get?type=http",
    "https://www.proxy-list.download/api/v1/get?type=https",
    "https://www.proxy-list.download/api/v1/get?type=socks4",
    "https://www.proxy-list.download/api/v1/get?type=socks5",
    "https://multiproxy.org/txt_all/proxy.txt",
    "https://www.sslproxies.org/",
    "https://www.us-proxy.org/",
    "https://www.socks-proxy.net/",
    "https://www.my-proxy.com/free-proxy-list.html",
    "https://www.proxy-listen.de/Proxy/Proxyliste.html",
    "https://www.proxyscan.io/download?type=http",
    "https://openproxy.space/list/http",
    "https://www.proxyrack.com/free-proxy-list/",
    "https://www.cool-proxy.net/proxies/http_proxy_list.txt",
    "https://www.proxy-daily.com/",
    "https://free-proxy-list.net/",
    # 30 nguồn mới
    "https://www.freeproxylists.net/",
    "https://www.proxy-list.org/english/index.php",
    "https://www.proxynova.com/proxy-server-list/",
    "https://www.freeproxy.world/",
    "https://www.proxyrotator.com/free-proxy-list/",
    "https://www.spys.one/en/http-proxy-list/",
    "https://www.cybersyndrome.net/pl.html",
    "https://www.proxyserverlist24.top/",
    "https://www.proxyscan.io/",
    "https://www.proxy-list.download/",
    "https://www.freeproxychecker.com/",
    "https://www.proxynova.com/",
    "https://www.proxy-listen.de/",
    "https://www.my-proxy.com/",
    "https://www.proxy-list.org/",
    "https://www.proxydb.net/",
    "https://www.proxy-list.download/HTTPS",
    "https://www.proxy-list.download/SOCKS4",
    "https://www.proxy-list.download/SOCKS5",
    "https://www.proxy-list.download/HTTP",
    "https://www.proxy-list.download/ALL",
    "https://www.proxy-list.download/api/v1/get?type=all",
    "https://www.proxy-list.download/api/v1/get?type=elite",
    "https://www.proxy-list.download/api/v1/get?type=anonymous",
    "https://www.proxy-list.download/api/v1/get?type=transparent",
    "https://www.proxy-list.download/api/v1/get?type=google",
    "https://www.proxy-list.download/api/v1/get?type=codeen",
    "https://www.proxy-list.download/api/v1/get?type=planetlab",
    "https://www.proxy-list.download/api/v1/get?type=tor",
    "https://www.proxy-list.download/api/v1/get?type=web"
]

class ProxyChecker(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🛡️ Proxy Checker Promax Ultra")
        self.setGeometry(100, 100, 900, 600)
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        self.label = QLabel("🔥 Proxy Checker GUI - Promax Ultra")
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("font-size: 22px; font-weight: bold; color: #1F618D;")
        self.layout.addWidget(self.label)

        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["IP", "Port", "Status"])
        self.layout.addWidget(self.table)

        self.progress = QProgressBar()
        self.layout.addWidget(self.progress)

        self.fetch_button = QPushButton("🌐 Lấy Proxy (50 nguồn)")
        self.fetch_button.clicked.connect(self.fetch_proxies)
        self.layout.addWidget(self.fetch_button)

        self.check_button = QPushButton("✅ Kiểm Tra Proxy")
        self.check_button.clicked.connect(self.check_all_proxies)
        self.layout.addWidget(self.check_button)

        self.save_button = QPushButton("💾 Lưu Proxy LIVE")
        self.save_button.clicked.connect(self.save_proxies)
        self.layout.addWidget(self.save_button)

        self.proxies = []

    def fetch_proxies(self):
        self.proxies.clear()
        self.table.setRowCount(0)
        self.progress.setValue(0)
        for url in proxy_sources:
            try:
                response = requests.get(url, timeout=10)
                lines = response.text.splitlines()
                for line in lines:
                    if ':' in line:
                        ip, port = line.strip().split(':')[0:2]
                        self.proxies.append((ip, port))
            except Exception:
                continue
        self.table.setRowCount(len(self.proxies))
        for i, (ip, port) in enumerate(self.proxies):
            self.table.setItem(i, 0, QTableWidgetItem(ip))
            self.table.setItem(i, 1, QTableWidgetItem(port))
            self.table.setItem(i, 2, QTableWidgetItem("🕓 Chưa kiểm tra"))
        self.progress.setMaximum(len(self.proxies))
        QMessageBox.information(self, "Hoàn tất", f"Đã lấy {len(self.proxies)} proxy từ 50 nguồn.")

    def check_proxy(self, row, ip, port):
        proxy = f"http://{ip}:{port}"
        try:
            response = requests.get("http://httpbin.org/ip", proxies={"http": proxy, "https": proxy}, timeout=5)
            status = "✅ LIVE" if response.status_code == 200 else "❌ DEAD"
        except:
            status = "❌ DEAD"
        self.table.setItem(row, 2, QTableWidgetItem(status))
        self.progress.setValue(self.progress.value() + 1)

    def check_all_proxies(self):
        if not self.proxies:
            QMessageBox.warning(self, "Lỗi", "Bạn cần lấy proxy trước khi kiểm tra.")
            return
        for i, (ip, port) in enumerate(self.proxies):
            threading.Thread(target=self.check_proxy, args=(i, ip, port)).start()

    def save_proxies(self):
        path, _ = QFileDialog.getSaveFileName(self, "Lưu Proxy", "proxy_live.txt", "Text Files (*.txt)")
        if path:
            with open(path, 'w') as f:
                for row in range(self.table.rowCount()):
                    ip = self.table.item(row, 0).text()
                    port = self.table.item(row, 1).text()
                    status = self.table.item(row, 2).text()
                    if "LIVE" in status:
                        f.write(f"{ip}:{port}\n")
            QMessageBox.information(self, "Đã lưu", "Proxy LIVE đã được lưu thành công.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ProxyChecker()
    window.show()
    sys.exit(app.exec_())
