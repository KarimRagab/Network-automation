import os
from openpyxl import Workbook

# 📌 الأجهزة
devices = [

    # Routers
    {"name": "R1", "ip": "192.168.62.1"},
    {"name": "R2", "ip": "192.168.63.2"},

    # Core Switches
    {"name": "Core1", "ip": "192.168.62.100"},
    {"name": "Core2", "ip": "192.168.64.100"},

    # Core1 Edge Switches
    {"name": "Core1-Edge1", "ip": "192.168.62.101"},
    {"name": "Core1-Edge2", "ip": "192.168.62.102"},
    {"name": "Core1-Edge3", "ip": "192.168.62.103"},
    {"name": "Core1-Edge4", "ip": "192.168.62.104"},

    # Core2 Edge Switches
    {"name": "Core2-Edge1", "ip": "192.168.64.101"},
    {"name": "Core2-Edge2", "ip": "192.168.64.102"},
    {"name": "Core2-Edge3", "ip": "192.168.64.103"},
    {"name": "Core2-Edge4", "ip": "192.168.64.104"},

    # PCs Network 62
    {"name": "PC1", "ip": "192.168.62.20"},
    {"name": "PC2", "ip": "192.168.62.21"},
    {"name": "PC3", "ip": "192.168.62.22"},
    {"name": "PC4", "ip": "192.168.62.23"},
    {"name": "PC5", "ip": "192.168.62.24"},
    {"name": "PC6", "ip": "192.168.62.25"},

    # PCs Network 64
    {"name": "PC7",  "ip": "192.168.64.40"},
    {"name": "PC8",  "ip": "192.168.64.41"},
    {"name": "PC9",  "ip": "192.168.64.42"},
    {"name": "PC10", "ip": "192.168.64.43"},
    {"name": "PC11", "ip": "192.168.64.44"},
    {"name": "PC12", "ip": "192.168.64.45"},
]

# 📊 Excel
wb = Workbook()
ws = wb.active
ws.title = "Network Status"

# 🧾 Header
ws.append(["Device", "IP Address", "Status"])

# 🔄 فحص الأجهزة
up_count = 0
down_count = 0

for device in devices:
    name = device["name"]
    ip = device["ip"]

    print(f"Checking {name} ({ip}) ...")

    # Ping (Windows)
    response = os.system(f"ping -n 1 {ip} >nul")

    if response == 0:
        status = "UP"
        up_count += 1
    else:
        status = "DOWN"
        down_count += 1

    ws.append([name, ip, status])

# 📊 Summary Sheet
ws2 = wb.create_sheet(title="Summary")
ws2.append(["Total Devices", len(devices)])
ws2.append(["UP", up_count])
ws2.append(["DOWN", down_count])

# 💾 Save file
wb.save("network_up_down_report.xlsx")

print("\n✅ DONE!")
print(f"UP: {up_count} | DOWN: {down_count}")
print("📂 File: network_up_down_report.xlsx")