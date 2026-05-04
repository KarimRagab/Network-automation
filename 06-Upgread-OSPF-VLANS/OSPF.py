from netmiko import ConnectHandler

HOSTS = ["192.168.62.1","192.168.63.2","192.168.62.","192.168.64."]
for ip in HOSTS:
     if ip == HOSTS[0]:
        print(ip)
        ssh_info = {
            'device_type': 'cisco_ios',
            "username" : "ciscor",
            "ip" : ip,
            "password" : "cisco",
            "secret": "cisco"
            }
    
        net_connect = ConnectHandler(**ssh_info)
        print("connected")
        net_connect.enable ()
        config_commands = [
            ' interface Ethernet1/0',
            '  ip add  192.168.63.1 255.255.255.0',
            ' no shu ']
        sentConfig = net_connect.send_config_set(config_commands)
        print("{}\n".format(sentConfig))
        command = ("sho ip interface br")
        input = net_connect.send_command(command)
        # print((input))
        config_commands = [
            'router ospf 1 ',
            ' net 192.168.62.0  0.0.0.255 are 0',' net 192.168.63.0  0.0.0.255 are 0',
            ]
        sentConfig = net_connect.send_config_set(config_commands)
        print(sentConfig)
        command = ("sho ip route ")
        input = net_connect.send_command(command)
        print((input))
        command = ("sho ip inter br ")
        input = net_connect.send_command(command)
        print((input))
        command = ("sho ip ospf neighbor ")
        input = net_connect.send_command(command)
        print((input))
        

     if ip == HOSTS[1]: 
        print(ip)
        ssh_info = {
            'device_type': 'cisco_ios',
            "username" : "ciscor",
            "ip" : ip,
            "password" : "cisco",
            "secret": "cisco"
            }

        net_connect = ConnectHandler(**ssh_info)
        print("connected")
        net_connect.enable ()

        config_commands = [
            ' inter e1/0',
            ' no shu '
           ]
        sentConfig = net_connect.send_config_set(config_commands)
        print(sentConfig)
        config_commands = [
            ' interface Ethernet1/0.20',
            '  ip add  192.168.64.2 255.255.255.0'
            ]
        sentConfig = net_connect.send_config_set(config_commands)
        print("{}\n".format(sentConfig))
        config_commands = [
            ' router ospf 1 ',
            ' net 192.168.63.0  0.0.0.255 are 0','  net 192.168.64.0  0.0.0.255 are 0'
            ]
        sentConfig = net_connect.send_config_set(config_commands)
        print(sentConfig)
        command = ("sho ip inter br ")
        input = net_connect.send_command(command)
        # print((input))
        command = ("sho ip route ")
        input = net_connect.send_command(command)
        print((input))
    
     if ip == HOSTS[2]:
        for oct in range (100,105):
                ssh_info = {
            'device_type': 'cisco_ios',
            "username" : "admin",
            "ip" : "192.168.62." + str(oct),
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
                        
     if ip == HOSTS[3]:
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
            
                
            

