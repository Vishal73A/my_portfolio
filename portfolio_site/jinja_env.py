from jinja2 import Environment
from django.contrib.staticfiles.storage import staticfiles_storage
from django.urls import reverse
from django.middleware.csrf import get_token

def environment(**options):
    env = Environment(**options)
    env.globals.update({
        'static': staticfiles_storage.url,
        'url': reverse,
        # Jinja helper for CSRF input
        'csrf_input': lambda request: f"<input type='hidden' name='csrfmiddlewaretoken' value='{get_token(request)}'>"
    })
    return env