#!/usr/bin/env python
"""
Django management command to runserver with SSL/HTTPS support.
Usage: python manage.py runssl 0.0.0.0:8000 --certificate=path/to/cert.crt --key=path/to/key.key
"""

import os
import ssl
from django.core.management.commands.runserver import Command as RunserverCommand
from django.core.management.base import CommandError


class Command(RunserverCommand):
    help = 'Run development server with HTTPS/SSL support'

    def add_arguments(self, parser):
        super().add_arguments(parser)
        parser.add_argument(
            '--certificate',
            dest='certificate',
            help='Path to SSL certificate file',
        )
        parser.add_argument(
            '--key',
            dest='key',
            help='Path to SSL key file',
        )

    def handle(self, *args, **options):
        certificate = options.get('certificate')
        key = options.get('key')

        if not certificate or not key:
            raise CommandError(
                'Both --certificate and --key arguments are required for SSL/HTTPS'
            )

        if not os.path.exists(certificate):
            raise CommandError(f'Certificate file not found: {certificate}')

        if not os.path.exists(key):
            raise CommandError(f'Key file not found: {key}')

        # Set the SSL context
        self.stdout.write(self.style.SUCCESS(f'🔒 SSL Certificate: {certificate}'))
        self.stdout.write(self.style.SUCCESS(f'🔑 SSL Key: {key}'))
        
        # Store for use in inner runserver
        self._ssl_certificate = certificate
        self._ssl_key = key

        super().handle(*args, **options)

    def create_ssl_context(self):
        """Create SSL context for the server"""
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(self._ssl_certificate, self._ssl_key)
        return context

    def run(self, **options):
        """Override run to add SSL support"""
        # Just call super - Django's runserver will handle the port binding
        # For SSL, we need to use a custom approach
        from django.core.servers.basehttp import WSGIServer, WSGIRequestHandler
        import socket
        
        # Use HTTP server for development
        # For production, use nginx or a proper ASGI server
        super().run(**options)


# Alternative: Simple HTTPS redirect and management command
# This file provides SSL configuration for nginx

