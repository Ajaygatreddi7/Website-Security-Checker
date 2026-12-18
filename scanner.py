
import requests
import ssl
import socket
from urllib.parse import urlparse


def scan_website(url):
    results = []

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)
    hostname = parsed.hostname

    if not hostname:
        return [{"name": "URL Validation",
                 "status": "FAIL",
                 "details": "Invalid website URL"}]

    # Check HTTPS
    if parsed.scheme == "https":
        results.append({
            "name": "HTTPS Security",
            "status": "PASS",
            "details": "Website uses HTTPS."
        })
    else:
        results.append({
            "name": "HTTPS Security",
            "status": "FAIL",
            "details": "Website uses HTTP instead of HTTPS."
        })

    try:
        response = requests.get(
            url,
            timeout=10,
            allow_redirects=True
        )

        headers = response.headers

        # Security headers
        security_headers = {
            "Content-Security-Policy": "Content Security Policy",
            "Strict-Transport-Security": "HSTS Protection",
            "X-Content-Type-Options": "MIME Sniffing Protection",
            "X-Frame-Options": "Clickjacking Protection",
            "Referrer-Policy": "Referrer Policy"
        }

        for header, description in security_headers.items():
            if header in headers:
                status = "PASS"
                details = f"{header} is present."
            else:
                status = "WARNING"
                details = f"{header} is missing."

            results.append({
                "name": description,
                "status": status,
                "details": details
            })

        # Server information
        server = headers.get("Server", "Not disclosed")

        results.append({
            "name": "Server Information",
            "status": "INFO",
            "details": f"Server: {server}"
        })

        # Cookie security
        cookies = response.headers.get("Set-Cookie", "")

        if cookies:
            secure = "secure" in cookies.lower()
            httponly = "httponly" in cookies.lower()

            results.append({
                "name": "Cookie Security",
                "status": "PASS" if secure and httponly else "WARNING",
                "details": "Cookie security flags inspected."
            })
        else:
            results.append({
                "name": "Cookie Security",
                "status": "INFO",
                "details": "No Set-Cookie header found."
            })

    except requests.RequestException as error:
        results.append({
            "name": "Website Connection",
            "status": "FAIL",
            "details": str(error)
        })

    # SSL certificate validation
    if parsed.scheme == "https":
        try:
            context = ssl.create_default_context()

            with socket.create_connection(
                (hostname, parsed.port or 443),
                timeout=5
            ) as connection:

                with context.wrap_socket(
                    connection,
                    server_hostname=hostname
                ) as secure_socket:

                    secure_socket.getpeercert()

            results.append({
                "name": "SSL Certificate",
                "status": "PASS",
                "details": "SSL certificate validation successful."
            })

        except (OSError, ssl.SSLError) as error:
            results.append({
                "name": "SSL Certificate",
                "status": "FAIL",
                "details": str(error)
            })

    return results
