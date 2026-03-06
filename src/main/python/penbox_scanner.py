import requests
import json

def run_scan(target, module):
    """Main scan function called from Java"""
    try:
        if module == "Attack Surface Mapper":
            return attack_surface_scan(target)
        elif module == "Subdomain Scanner":
            return subdomain_scan(target)
        elif module == "Port Scanner":
            return port_scan(target)
        elif module == "HTTP Headers":
            return headers_scan(target)
        elif module == "SSL Checker":
            return ssl_scan(target)
        elif module == "Tech Detector":
            return tech_scan(target)
        elif module == "XSS Scanner":
            return xss_scan(target)
        elif module == "Directory Brute":
            return dir_scan(target)
        else:
            return "Unknown module selected"
    except Exception as e:
        return f"Error: {str(e)}"

def headers_scan(target):
    """Basic HTTP headers scan"""
    try:
        response = requests.get(f'http://{target}', timeout=10)
        result = f"HTTP Headers Scan for {target}:\n\n"
        result += f"Status Code: {response.status_code}\n\n"
        
        security_headers = ['x-frame-options', 'content-security-policy', 'strict-transport-security']
        result += "Security Headers:\n"
        for header in security_headers:
            if header in response.headers:
                result += f"✓ {header}: Present\n"
            else:
                result += f"✗ {header}: Missing\n"
        
        return result
    except Exception as e:
        return f"Error scanning {target}: {str(e)}"

def subdomain_scan(target):
    """Basic subdomain enumeration"""
    subdomains = ['www', 'mail', 'ftp', 'admin', 'api', 'blog', 'dev', 'test']
    result = f"Subdomain Scan for {target}:\n\n"
    found = 0
    
    for sub in subdomains:
        try:
            response = requests.get(f'http://{sub}.{target}', timeout=5)
            if response.status_code == 200:
                result += f"✓ {sub}.{target}\n"
                found += 1
        except:
            pass
    
    result += f"\nFound {found} active subdomains"
    return result

def port_scan(target):
    """Basic port connectivity check"""
    import socket
    ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 993, 995]
    result = f"Port Scan for {target}:\n\n"
    open_ports = 0
    
    for port in ports:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            result_code = sock.connect_ex((target, port))
            if result_code == 0:
                result += f"✓ Port {port}: Open\n"
                open_ports += 1
            sock.close()
        except:
            pass
    
    result += f"\nFound {open_ports} open ports"
    return result

def ssl_scan(target):
    """Basic SSL certificate check"""
    import ssl
    import socket
    
    try:
        context = ssl.create_default_context()
        with socket.create_connection((target, 443), timeout=10) as sock:
            with context.wrap_socket(sock, server_hostname=target) as ssock:
                cert = ssock.getpeercert()
                result = f"SSL Certificate for {target}:\n\n"
                result += f"Subject: {cert.get('subject', 'Unknown')}\n"
                result += f"Issuer: {cert.get('issuer', 'Unknown')}\n"
                result += f"Version: {cert.get('version', 'Unknown')}\n"
                return result
    except Exception as e:
        return f"SSL scan failed for {target}: {str(e)}"

def tech_scan(target):
    """Basic technology detection"""
    try:
        response = requests.get(f'http://{target}', timeout=10)
        result = f"Technology Detection for {target}:\n\n"
        
        headers = response.headers
        if 'server' in headers:
            result += f"Server: {headers['server']}\n"
        if 'x-powered-by' in headers:
            result += f"Powered By: {headers['x-powered-by']}\n"
        
        content = response.text.lower()
        if 'wordpress' in content:
            result += "CMS: WordPress detected\n"
        if 'drupal' in content:
            result += "CMS: Drupal detected\n"
        
        return result
    except Exception as e:
        return f"Tech scan failed for {target}: {str(e)}"

def xss_scan(target):
    """Basic XSS vulnerability check"""
    payloads = ['<script>alert(1)</script>', '"><script>alert(1)</script>']
    result = f"XSS Scan for {target}:\n\n"
    
    try:
        for payload in payloads:
            response = requests.get(f'http://{target}?q={payload}', timeout=10)
            if payload in response.text:
                result += f"⚠ Potential XSS vulnerability found\n"
                break
        else:
            result += "✓ No obvious XSS vulnerabilities found\n"
        
        return result
    except Exception as e:
        return f"XSS scan failed for {target}: {str(e)}"

def dir_scan(target):
    """Basic directory enumeration"""
    dirs = ['admin', 'login', 'wp-admin', 'backup', 'config', 'test']
    result = f"Directory Scan for {target}:\n\n"
    found = 0
    
    for directory in dirs:
        try:
            response = requests.get(f'http://{target}/{directory}', timeout=5)
            if response.status_code == 200:
                result += f"✓ /{directory} - Found\n"
                found += 1
        except:
            pass
    
    result += f"\nFound {found} accessible directories"
    return result

def attack_surface_scan(target):
    """Comprehensive attack surface mapping"""
    result = f"Attack Surface Mapping for {target}:\n\n"
    
    # Run multiple scans
    result += "=== HTTP Headers ===\n"
    result += headers_scan(target) + "\n\n"
    
    result += "=== Subdomain Enumeration ===\n"
    result += subdomain_scan(target) + "\n\n"
    
    result += "=== Port Scanning ===\n"
    result += port_scan(target) + "\n\n"
    
    return result