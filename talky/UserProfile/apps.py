from django.apps import AppConfig

class UserprofileConfig(AppConfig):
    name = 'UserProfile'

    def ready(self):
        import UserProfile.signals
