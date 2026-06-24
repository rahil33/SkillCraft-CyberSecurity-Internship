# ==========================================
# SkillCraft Technology
# Cyber Security Internship
# Task 04 - Network Packet Analyzer
# Author: Mohammed Rahil
# ==========================================

from scapy.all import *


def analyze_packet(packet):

    print("\n================================")
    print("        Packet Captured")
    print("================================")


    if packet.haslayer(IP):

        source_ip = packet[IP].src
        destination_ip = packet[IP].dst


        print("Source IP      :", source_ip)
        print("Destination IP :", destination_ip)


        if packet.haslayer(TCP):

            print("Protocol       : TCP")

            print(
                "Source Port    :",
                packet[TCP].sport
            )

            print(
                "Destination Port:",
                packet[TCP].dport
            )


        elif packet.haslayer(UDP):

            print("Protocol       : UDP")

            print(
                "Source Port    :",
                packet[UDP].sport
            )

            print(
                "Destination Port:",
                packet[UDP].dport
            )


        else:

            print(
                "Protocol Number:",
                packet[IP].proto
            )


        if packet.haslayer(Raw):

            print("\nPayload Data:")

            print(
                packet[Raw].load[:100]
            )


print("""
==================================
 Network Packet Analyzer
 SkillCraft Cyber Security Task 04
==================================

Capturing Packets...
Press CTRL + C to stop

""")


sniff(
    prn=analyze_packet,
    store=False
)
