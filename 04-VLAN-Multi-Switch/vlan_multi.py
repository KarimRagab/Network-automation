from netmiko import ConnectHandler
for oct in range (100,105):
    ssh_info = {
    'device_type': 'cisco_ios',
    "username" : "admin",
    "ip" : "192.168.64." + str(oct),
    "password" : "cisco",
    "secret": "cisco"
    }
    print("ssh to Host" + str(oct))
    net_connect = ConnectHandler(**ssh_info)
    print("connected")
    for n in ssh_info:
      net_connect.enable()
    for vlan in range(2,20): 
     config =["vlan " + str(vlan),]
     output = net_connect.send_config_set(config)
     print(output)
    net_connect.disconnect()