import socket
import requests
import json

def get_all_ips(domain):
    """Fetch all IPs for the domain using DNS resolution."""
    try:
        # getaddrinfo returns all associated IPs for the domain
        ips = list(set([result[4][0] for result in socket.getaddrinfo(domain, None)]))
        return ips
    except Exception as e:
        print(f"[!] Error fetching IPs: {e}")
        return []

def get_ip_info(ip):
    """Get location and owner info for each IP using ipinfo.io"""
    try:
        url = f"https://ipinfo.io/{ip}/json"
        resp = requests.get(url).json()
        return {
            "ip": ip,
            "city": resp.get("city", "N/A"),
            "region": resp.get("region", "N/A"),
            "country": resp.get("country", "N/A"),
            "org": resp.get("org", "N/A"),
            "loc": resp.get("loc", "N/A")
        }
    except Exception as e:
        return {"ip": ip, "error": str(e)}

def main():
    domain = input("Enter domain name (e.g., google.com): ")
    print(f"\n[+] Gathering information for {domain}...\n")

    # Get all IP addresses
    ips = get_all_ips(domain)
    if not ips:
        print("[!] No IPs found. Exiting.")
        return

    print(f"[+] Found {len(ips)} IP address(es):\n")
    for ip in ips:
        print(f"  - {ip}")

    print("\n[+] Fetching location and ownership info...\n")
    for ip in ips:
        info = get_ip_info(ip)
        if "error" in info:
            print(f"[!] Error for {ip}: {info['error']}")
        else:
            print(f"IP: {info['ip']}")
            print(f"  Country: {info['country']}")
            print(f"  Region: {info['region']}")
            print(f"  City: {info['city']}")
            print(f"  Org: {info['org']}")
            print(f"  Location: {info['loc']}\n")

if __name__ == "__main__":
    main()
