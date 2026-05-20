"""
WSGI configuration for HealthNexus.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'nexus_core.settings')

application = get_wsgi_application()
