import uuid
from hashlib import sha256

from django.db.models import Model
from django.utils import timezone

from utils.exceptions import BadRequestError

DATE_FORMAT = '%Y-%m-%d'


def hash256(data):
    return str(sha256(data.encode('utf-8')).hexdigest())


def _gen_uuid() -> str:
    return uuid.uuid4().hex


def _model_to_json(model: Model):
    data = {}
    for _field in model._meta.get_fields():
        data[_field] = getattr(model, _field)
    return data


def string_to_date(s: str):
    try:
        return timezone.datetime.strptime(s, DATE_FORMAT)
    except ValueError:
        raise BadRequestError(
            f"Error parsing date {s} in format {DATE_FORMAT}")
