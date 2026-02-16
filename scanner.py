

import nmap

def scan_target(target):
    nm = nmap.PortScanner()
    
    print(f"Scanning {target}...\n")
    
    nm.scan(target, '1-1024')  # Scan first 1024 ports
    
    results = []
    
    for host in nm.all_hosts():
        for proto in nm[host].all_protocols():
            ports = nm[host][proto].keys()
            
            for port in ports:
                state = nm[host][proto][port]['state']
                service = nm[host][proto][port]['name']
                
                if state == 'open':
                    results.append({
                        "port": port,
                        "service": service
                    })
                    
    return results

if __name__ == "__main__":
    target = input("Enter Target IP: ")
    
    scan_results = scan_target(target)
    
    if scan_results:
        generate_report(target, scan_results)
    else:
        print("No open ports found.")
