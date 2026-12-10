#!/usr/bin/env python3
"""
Script para generar certificados SSL autofirmados usando Python
"""

import os
import ssl
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.backends import default_backend
from datetime import datetime, timedelta

def generate_ssl_cert():
    """Genera certificados SSL autofirmados"""

    # Crear directorio si no existe
    cert_dir = "ssl_certs"
    if not os.path.exists(cert_dir):
        os.makedirs(cert_dir)

    # Generar clave privada
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
        backend=default_backend()
    )

    # Generar clave pública
    public_key = private_key.public_key()

    # Crear certificado
    subject = issuer = x509.Name([
        x509.NameAttribute(NameOID.COUNTRY_NAME, "MX"),
        x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, "Mexico"),
        x509.NameAttribute(NameOID.LOCALITY_NAME, "Mexico"),
        x509.NameAttribute(NameOID.ORGANIZATION_NAME, "IUISA"),
        x509.NameAttribute(NameOID.ORGANIZATIONAL_UNIT_NAME, "IT"),
        x509.NameAttribute(NameOID.COMMON_NAME, "192.168.21.189"),
    ])

    cert = x509.CertificateBuilder().subject_name(
        subject
    ).issuer_name(
        issuer
    ).public_key(
        public_key
    ).serial_number(
        x509.random_serial_number()
    ).not_valid_before(
        datetime.utcnow()
    ).not_valid_after(
        datetime.utcnow() + timedelta(days=365)
    ).add_extension(
        x509.SubjectAlternativeName([
            x509.DNSName("192.168.21.189"),
            x509.DNSName("localhost"),
        ]),
        critical=False,
    ).sign(private_key, hashes.SHA256(), default_backend())

    # Guardar clave privada
    with open(os.path.join(cert_dir, "server.key"), "wb") as f:
        f.write(private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        ))

    # Guardar certificado
    with open(os.path.join(cert_dir, "server.crt"), "wb") as f:
        f.write(cert.public_bytes(serialization.Encoding.PEM))

    print("✅ Certificados SSL generados exitosamente!")
    print(f"📁 Ubicación: {cert_dir}/")
    print("   - server.key (clave privada)")
    print("   - server.crt (certificado)")

if __name__ == "__main__":
    try:
        generate_ssl_cert()
    except ImportError:
        print("❌ Error: Se requiere el paquete 'cryptography'")
        print("Instalar con: pip install cryptography")
    except Exception as e:
        print(f"❌ Error generando certificados: {e}")
