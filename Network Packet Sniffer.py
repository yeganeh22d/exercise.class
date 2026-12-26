from scapy.all import *
from scapy.all import get_if_list
from scapy.all import IP,TCP,UDP,ICMP,IPv6,ARP

class NetworkSniffer:
    def __init__(self):
        self.interfaces=get_if_list()
        self.packets=[]
    def show_interfaces(self):
        print("Available Network Interfaces:")
        for i in range(len(self.interfaces)):
            print(i+1,"-",self.interfaces[i])
    def select_interface(self):
        self.show_interfaces()
        choice=int(input("\nSelect interface number: "))
        if choice<1 or choice>len(self.interfaces):
            print("Invalid choice!")
            return None
        return self.interfaces[choice-1]
    def capture_packets(self,interface):
        print("\nCapturing 100 packets...")
        self.packets=sniff(iface=interface,count=100)
        print("\nCapture completed!")
    def show_packets(self):
        for i, packet in enumerate(self.packets):
            print("\n-------------------------")
            print("Packet Number:",i+1)
            print("Packet Size:",len(packet),"Bytes")
            if IP in packet:
                print("Source IP:",packet[IP].src)
                print("Destination IP:",packet[IP].dst)
                if TCP in packet:
                    print("Protocol: TCP")
                    print("Source Port:",packet[TCP].sport)
                    print("Destination Port:",packet[TCP].dport)
                elif UDP in packet:
                    print("Protocol: UDP")
                    print("Source Port:",packet[UDP].sport)
                    print("Destination Port:",packet[UDP].dport)
                elif ICMP in packet:
                    print("Protocol: ICMP")
                else:
                    print("Protocol:",packet[IP].proto)
            elif IPv6 in packet:
                print("Source IP:",packet[IPv6].src)
                print("Destination IP:",packet[IPv6].dst)
                print("Protocol: IPv6")
            elif ARP in packet:
                print("Protocol: ARP")
                print("Source IP:",packet[ARP].psrc)
                print("Destination IP:",packet[ARP].pdst)
            else:
                print("Protocol: Unknown")
sniffer = NetworkSniffer()
interface = sniffer.select_interface()
if interface is not None:
    sniffer.capture_packets(interface)
    sniffer.show_packets()