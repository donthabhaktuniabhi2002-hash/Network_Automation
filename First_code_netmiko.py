from netmiko import ConnectHandler

Device = {
    "device_type":"cisco_nxos",
    "host":"sbx-nxos-mgmt.cisco.com",
    "username":"admin",
    "password":"Admin_1234!"

}

connection = ConnectHandler(**Device)
output1 =connection.send_command("Sh ip interface brief")
output2=connection.send_command("sh run")

print(output1)
print(output2)

connection.disconnect()

