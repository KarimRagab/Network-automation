from netmiko import ConnectHandler
from openpyxl import Workbook

# 📌 الأجهزة بتاعتك
devices = [
    {"device_type": "cisco_ios", "host": "192.168.62.1", "username": "ciscor", "password": "cisco", "name": "R1"},
    {"device_type": "cisco_ios", "host": "192.168.63.2", "username": "ciscor", "password": "cisco", "name": "R2"},
    {"device_type": "cisco_ios", "host": "192.168.62.100", "username": "admin", "password": "cisco", "name": "Core1"},
    {"device_type": "cisco_ios", "host": "192.168.64.100", "username": "admin", "password": "cisco", "name": "Core2"},
    {"device_type": "cisco_ios", "host": "192.168.62.101", "username": "admin", "password": "cisco", "name": "Edge1"},
    {"device_type": "cisco_ios", "host": "192.168.62.102", "username": "admin", "password": "cisco", "name": "Edge2"},
    {"device_type": "cisco_ios", "host": "192.168.62.103", "username": "admin", "password": "cisco", "name": "Edge3"},
    {"device_type": "cisco_ios", "host": "192.168.62.104", "username": "admin", "password": "cisco", "name": "Edge4"},
    
    {"device_type": "cisco_ios", "host": "192.168.64.101", "username": "admin", "password": "cisco", "name": "edge1"},
    {"device_type": "cisco_ios", "host": "192.168.64.102", "username": "admin", "password": "cisco", "name": "edge2"},
    {"device_type": "cisco_ios", "host": "192.168.64.103", "username": "admin", "password": "cisco", "name": "edge3"},
    {"device_type": "cisco_ios", "host": "192.168.64.104", "username": "admin", "password": "cisco", "name": "edge4"},

]

# 📊 إنشاء Excel
wb = Workbook()
ws = wb.active
ws.title = "Network IP Plan"

# 📌 Headers
ws.append(["Device", "Interface", "IP Address", "Status"])

# 🔄 Loop على كل جهاز
for device in devices:
    try:
        device_info = device.copy()
        device_name = device_info.pop("name")  # يشيل name

        conn = ConnectHandler(**device_info)
        output = conn.send_command("show ip interface brief")

        lines = output.splitlines()[1:]

        for line in lines:
            if "unassigned" not in line:
                parts = line.split()
                ws.append([
                    device["name"],
                    parts[0],
                    parts[1],
                    parts[4]
                ])

        conn.disconnect()

    except Exception as e:
        print(f"Error with {device['name']}:", e)

# 💾 حفظ الملف
wb.save("network_ips.xlsx")

print("✅ Done! Excel file created")