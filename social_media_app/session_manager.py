from utils.db_query import _get_obj_by_id
from utils.exceptions import NotFoundError

from .models import SiteUser


def _fetch_user_in_session(request, suppress_not_found=True):
    if 'user_id' not in request.session:
        return

    try:
        _user_id_in_session = request.session.get('user_id')
        return _get_obj_by_id(SiteUser, _user_id_in_session)
    except NotFoundError as e:
        if suppress_not_found is True:
            del request.session['user_id']
        else:
            raise e


def _remove_user_from_session(request):
    if 'user_id' in request.session:
        del request.session['user_id']


def _add_user_in_session(request, user_id):
    request.session['user_id'] = user_id
