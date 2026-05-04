
import paramiko
import getpass
from time import sleep

hostname = input("Hostname: ")
username = input("Username: ")
password = input("Password: ")

ssh = paramiko.SSHClient()

# Load SSH host keys.
ssh.load_system_host_keys()
# Add SSH host key automatically if needed.
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
# Connect to router using username/password authentication.
ssh.connect(hostname,
            username=username,
            password=password,
            look_for_keys=False )
print("succesfull connection ")
print('\nExecuting command...')
remote_conn = ssh.invoke_shell()
remote_conn.send("enable\n")
remote_conn.send("123\n")
remote_conn.send("config t\n")
for n in range (2,100):
    remote_conn.send("VLAN " + str(n) +  "\n")
    sleep(.5)
print('\n -------------- Print --------------')
remote_conn.send("do show vlan brief\n")
sleep(.5)
print('\n -------------- Print --------------')
output = remote_conn.recv(999999)
print(output.decode())
print('\n -------------- Print --------------')
print('\nTask completed.')
ssh.close()
print('\nSSH Connection Closed.')


