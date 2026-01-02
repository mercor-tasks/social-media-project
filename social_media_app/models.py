from django.db import models
from django.forms import model_to_dict
from django.utils import timezone


class SerializableModel:

    def _to_json(self):
        return model_to_dict(self)


class SiteUser(models.Model, SerializableModel):
    name = models.CharField(max_length=128)
    email = models.EmailField(max_length=256, unique=True)
    password = models.CharField(max_length=256)

    biodata = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name

    def _to_json(self):
        return {
            'name': self.name,
            'email': self.email,
            'bio': self.biodata,
            'connections': self.get_connection_count(),
        }

    def get_connections(self):
        return self.from_user_connections.all() | self.to_user_connections.all()

    def get_connection_count(self):
        return self.get_connections().count()


class ConnectionRequest(models.Model):
    from_user = models.ForeignKey(SiteUser,
                                  on_delete=models.CASCADE,
                                  related_name='sent_requests')
    to_user = models.ForeignKey(SiteUser,
                                on_delete=models.CASCADE,
                                related_name='received_requests')

    def _to_json(self):
        return {
            'from': self.from_user.name,
            'to': self.to_user.name,
        }


class Connection(models.Model):
    user1 = models.ForeignKey(SiteUser,
                              on_delete=models.CASCADE,
                              related_name='from_user_connections')
    user2 = models.ForeignKey(SiteUser,
                              on_delete=models.CASCADE,
                              related_name='to_user_connections')

    def _to_json(self):
        return {
            'from': self.user1.name,
            'to': self.user2.name,
        }
