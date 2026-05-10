import requests
import socket
import whois
from ipwhois import IPWhois

print("╔══════════════════════════════════════╗")
print("║       GENG GENG SUB_DOM SCANNER      ║")
print("║     Created By: Batang_Malate_13     ║")
print("╚══════════════════════════════════════╝")

domain = input("Enter mo yung domain geng: ")

subs = ["www", "mail", "api", "admin", "test", "dev", "shop"]

# ----------------------------
# dns resolver pre kinoconvert niya yung domain name into ip
# ----------------------------
def get_ip(host):
    try:
        return socket.gethostbyname(host)
    except:
        return None


# ----------------------------
# whosis para malaman mo kanino naka register tong fucking webiste na to
# ----------------------------
def get_whois(domain):
    try:
        w = whois.whois(domain)
        print("\n[ WHOIS INFO ]")
        print("[+] Domain:", domain)
        print("[+] Registrar:", w.registrar)
        print("[+] Country:", w.country)
        print("[+] Creation Date:", w.creation_date)
    except:
        pass


# ----------------------------
# ASN / Hosting Provider para mmalaman mo sinong provider may hawak ng net infra nila geng
# ----------------------------
def get_hosting_provider(ip):
    try:
        obj = IPWhois(ip)
        res = obj.lookup_rdap()

        network = res.get("network", {})
        name = network.get("name")
        country = network.get("country")

        print("\n[ HOSTING INFO ]")
        print("[+] ASN Name:", name)
        print("[+] Country:", country)

        if name:
            name_lower = name.lower()

            if "amazon" in name_lower or "aws" in name_lower:
                print("[+] Provider: AWS")

            elif "cloudflare" in name_lower:
                print("[+] Provider: Cloudflare")

            elif "ovh" in name_lower:
                print("[+] Provider: OVH")

            elif "google" in name_lower:
                print("[+] Provider: Google Cloud")

            elif "microsoft" in name_lower:
                print("[+] Provider: Azure")

    except:
        pass


# ----------------------------
# Reverse IP Lookup hanapin mo yung ip para malaman mo ano ano pa yung subdomain niyang putanginang website na yan
# ----------------------------
def reverse_ip(ip):
    try:
        print("\n[ REVERSE IP ]")
        url = f"https://api.hackertarget.com/reverseiplookup/?q={ip}"
        r = requests.get(url, timeout=5)

        if "error" not in r.text.lower():
            print(r.text)
    except:
        pass


# ----------------------------
# port scanner pre alam mo na yan HAHAH
# ----------------------------
def scan_ports(ip):

    print("\n[ PORT SCAN ]")

    ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 3306, 3389, 8080]

    for port in ports:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)

            result = sock.connect_ex((ip, port))

            if result == 0:
                print(f"[+] Port Open: {port}")

            sock.close()

        except:
            pass


# ----------------------------
# subdomain scanner
# ----------------------------
def scan(url, host):

    try:
        r = requests.get(url, timeout=5)

        if r.status_code != 200:
            return

        print("\n[+] FOUND:", url)
        print("[+] Status:", r.status_code)

        ip = get_ip(host)

        if ip:
            print("[+] IP:", ip)

            get_hosting_provider(ip)
            reverse_ip(ip)

            # 🔥 PORT SCAN ADDED HERE
            scan_ports(ip)

        server = r.headers.get("Server")
        if server:
            print("[+] Server:", server)

        powered = r.headers.get("X-Powered-By")
        if powered:
            print("[+] Powered-By:", powered)

        text = r.text.lower()

        if "wordpress" in text:
            print("[+] CMS: WordPress")

        if "login" in text:
            print("[+] Login page detected")

    except requests.RequestException:
        pass



get_whois(domain)

# ----------------------------
# Takbong paking SCANNER
# ----------------------------
for sub in subs:

    host = f"{sub}.{domain}"

    scan(f"http://{host}", host)
    scan(f"https://{host}", host)
    
    
    
    
    
    
    #after niyo idownload yung files i-run niyo muna sa terminal ng vscode wag sa terminal agad ng kali. kasi may lumalabas na pkg-error
    #HAPPY SCANN MGA BWAKANGINAMO