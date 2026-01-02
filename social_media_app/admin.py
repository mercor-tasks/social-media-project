from django.contrib import admin

from .models import Connection, ConnectionRequest, SiteUser

admin.site.register([
    SiteUser,
    ConnectionRequest,
    Connection
])
