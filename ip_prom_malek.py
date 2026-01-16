import ipaddress
import socket
import math
import time

def ip_info(ip_input,subnet_mask=0):

    ip_iface = ipaddress.IPv4Interface(ip_input)
    ip_addr = ip_iface.ip
    net = ip_iface.network
    
    first_octet = int(ip_addr.exploded.split('.')[0])
    if 1 <= first_octet <= 126:
        class_ip = "class A /8 255.0.0.0"
    elif 128 <= first_octet <= 191:
        class_ip = "class B /16 255.255.0.0"
    elif 192 <= first_octet <= 223:
        class_ip = "class C /24 255.255.255.0"
    elif 224 <= first_octet <= 239:
        class_ip = "class D"
    else:
        class_ip = "class E"

    if ip_addr.is_global:
        ip_kind = ip_addr.compressed + " is public"
    else:
        ip_kind = ip_addr.compressed + " is private"


    network_text = net.with_prefixlen
    host_text = net.with_hostmask
    broadcast_text = str(net.broadcast_address)
    hosts_text = ", ".join([str(h) for h in net.hosts()])
    
    
    cas1='True' if ip_addr.is_multicast else 'False'
    cas2='True' if ip_addr.is_loopback else 'False'
    cas3='True' if ip_addr.is_reserved else 'False'
    multi=' multicast :'+cas1+"\n"
    loop='loopback :'+cas2+"\n"
    reserve="reserved :"+cas3+"\n"
    if subnet_mask!=0:
        emprunter = math.ceil(math.log2(subnet_mask))
        new_sous_mask = net.prefixlen + emprunter
        subnets_new = list(net.subnets(new_prefix=new_sous_mask))
        subnets_txt=",".join(str(x) for x in subnets_new)

    with open("output.txt", "w") as f:
        f.write("-"*10+"logs of "+str(ip_addr)+"-"*10 +"\n")
        f.write("Adresse IP: " + str(ip_addr) + "\n")
        f.write("Classe: " + class_ip + "\n")
        f.write("Type: " + ip_kind + "\n")
        f.write("Réseau: " + network_text + "\n")
        f.write("Host mask: " + str(host_text) + "\n")
        f.write("Broadcast: " + str(broadcast_text) + "\n")
        f.write("Hosts: " + hosts_text + "\n")
        f.write(f"Subnet mask: {net.netmask}\n")
        try:
            hostname = socket.gethostbyaddr(str(ip_addr))[0]
        except:
            hostname='no hostname found desolage'
        f.write(f"hostname : {hostname} \n")
        f.write(multi)
        f.write(loop)
        f.write(reserve)
        if subnet_mask!=0:
            f.write(f"subnets : {subnets_txt} \n")
        
        
        
if __name__ == "__main__":
    user_ip = input("Donner une adresse IP x.x.x.x/mask : ")
    subnet_mask = int(input("donner le mask sous_reseaux: "))
    debut=time.time() 
    ip_info(user_ip,subnet_mask)
    fin=time.time()
    print("running time :",str(fin-debut))
