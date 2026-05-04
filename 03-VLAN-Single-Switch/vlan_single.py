from netmiko import ConnectHandler
cisco_SWs= ["192.168.62.101","192.168.62.102","192.168.62.103","192.168.62.104"]
for ip in cisco_SWs:
     ssh_info = {
               "host"   : ip.strip(),
                "username" : "username",
                "password" : "cisco",
                "secret" : "123",
                "device_type" : "cisco_ios"}
net_connect = ConnectHandler(**ssh_info)
for n in range (2,14):
    output = net_connect.send_config_set("VLAN " + str(n) +  "\n")
    print(output)