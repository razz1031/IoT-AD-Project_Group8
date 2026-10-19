from scapy.all import rdpcap, wrpcap, Ether, IP, TCP, UDP, Raw
import os

#modifies timing of pcap file
def time_manip(pcap):
    delay = int(input("Delay Amount(secs): "))

    for pkt in pcap:
        pkt.time += delay

#modifies length of the pcap file
def length_manip(pcap):
    #read in user added hex string for payload
    user_addition = input("Enter new payload(hex): ")
    #convert from hex to binary
    user_addition = bin(int(user_addition))

    #add string to each packet with Raw layer in pcap
    for pkt in pcap:
        if pkt.haslayer(Raw):
            curr_payload = bytes(pkt[Raw])
            mod_payload = curr_payload + user_addition
            pkt[Raw].load = mod_payload

#modifies the IP header of pcap file
def ip_manip(pcap):
    #get Source and Destination IP Addresses
    src = input("New source IP Address: ")
    dest = input("New destination IP Address: ")

    #replace IP in every packet in pcap
    for pkt in pcap:
        if IP in pkt:
            pkt[IP].src = src
            pkt[IP].src = dest

#modifies the MAC addresses of pcap file
def mac_manip(pcap):
   src = input("New source MAC Address") 
   dest = input("New destination MAC Address")

   #replace MAC in every packet in pcap
   for pkt in pcap:
       if pkt.hasLayer(Ether):
           pkt[Ether].src = src
           pkt[Ether].dst = dest

def main():
    #pcap file to modify
    packet = rdpcap("/Users/aidensalinas/CompSec/GroupProject/IoT-AD-Project_Group8/original/Dataset/Profile trace/amazonplug.pcap")

    #set loop
    repeat = True
    while(repeat):
        #user selects modification
        print("0: QUIT")
        print("1: Time Modification\n")
        print("2: Packet Length Modification\n")
        print("3: Packet IP Modification\n")
        print("4: Packet MAC Modification")
        choice = int(input("Select Modification: "))

        match choice:
            case 0:
                repeat = False
            case 1:
                time_manip(packet)
            case 2:
                length_manip(packet)
            case 3:
                ip_manip(packet)
            case 4:
                mac_manip(packet)

    #delete all old lengths and checksums so Scapy recalculates them
    for pkt in packet:
        if pkt.haslayer(IP):
            del pkt[IP].len
            del pkt[IP].chksum

    #saves file under given name
    file = input("File to save to: ")
    wrpcap(file, packet)


if __name__ == '__main__':
    main()