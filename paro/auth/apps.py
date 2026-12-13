from django.apps import AppConfig


class AuthConfig(AppConfig):
    name = 'auth'
    label = 'auth_app' # evitar conflito no settings
