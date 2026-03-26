import sys
import os

path = '/home/krishna9100/BUSINESSDJANGO'   # ✅ YOUR REAL PROJECT
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'business.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()