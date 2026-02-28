#Number One
#Write a python script to calculate the total bandwidth usage given a list of interface speeds(in MBps)

#This is a list of network interface speeds in Mbps
Interface_Speeds_Mbps = [200,50,10,1000,75,25,40]

#calculating the total bandwidth using the built-in sum funtion
Total_Bandwidth_Mbps = sum(Interface_Speeds_Mbps)

#print(f"Interface Speeds(Mbps):{Interface_Speeds_Mbps}")
#print(f"Total Bandwidth Usage: {Total_Bandwidth_Mbps} Mbps")

#Number Two
#Implement a function to convert IP address octet value to decimal
#import ipaddress

#def get_ip_int(ip_string):
    #This is to convert IPvAddress from string to integer
 #   return int(ipaddress.IPv4Address(ip_string))

#print(get_ip_int("192.168.1.1"))

#Number Three

#def get_netmask(cidr):
    #Ensure CIDR is an integer between 0 and 32
    
    #if not (0 <= cidr <= 32):
     #   raise ValueError("CIDR must be between 0 and 32")
    
    # Create a 32-bit mask with 'cidr' number of 1s followed by 0s
    
    #mask = (0xFFFFFFFF >> (32 - cidr)) << (32 - cidr)

    # Convert to dotted decimal format

    #subnet_mask = ".".join(str((mask >> (8 * i)) & 0xFF) for i in reversed(range(4))) 
    #return subnet_mask


#Number Four

#import re

#config_data = """
#!
#version 15.2
#service password-encryption
#!
#hostname core-switch-01
#!
#interface GigabitEthernet0/1
#description Uplink to ISP
#ip address 192.168.1.1 255.255.255.0
#!
#"""

#def get_hostname(config):
    #match = re.search(r'^hostname\s+(\S+)', config, re.MULTILINE)

   # if match:
  #      return match.group(1)
 #   return "Hostname not found"


#device_name = get_hostname((config_data))
#print(f"Parsed Hostname: {device_name}")


#Number Five
import re

Show_ip_brief = """
Interface               IP-Address      OK? Method Status                 Protocol
GigabitEthernet0/0      192.169.1.1     YES NVRAM  up                     up
GigabitRthernet0/1      unassigned      YES unset  down                   down
Loopback0               10.1.1.1        YES manual up                     up
Vlan1                   10.10.10.1      YES manual administratively down  down
"""

def parse_int_brief(output):

    pattern = r'^(\S+)\s+(\S+)\s+\w+\s+(.+?)\s+(\S+)$'

    interfaces = []

    for match in re.finditer(pattern, output, re.MULTILINE):

        if match.group(1) == "Interface":
            continue
        interfaces.append({
            "interface":match.group(1),
            "ip_address": match.group(2),
            "status": match.group(3).strip(),
            "protocol": match.group(4)  
        })

    return interfaces


parsed_data = parse_int_brief(show_ip_brief)

interface_names = [i["interface"] for i in parsed_data]
print(f"Interface Found: {interface_names}")