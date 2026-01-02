import json

from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.csrf import csrf_exempt

from utils.decorators import handle_exception
from utils.exceptions import ConflictError, NotFoundError, UnAuthorizedError
from utils.utils import hash256
from utils.validators import validate_none_empty, validate_password

from .models import Connection, ConnectionRequest, SiteUser
from .session_manager import (_add_user_in_session, _fetch_user_in_session,
                              _remove_user_from_session)

RESPONSE_OK = {
    "message": "ok",
}


@method_decorator([csrf_exempt, handle_exception],
                  name='dispatch')
class HomeView(View):
    def get(self, request):
        user = _fetch_user_in_session(request)
        if not user:
            return redirect('social_media_app:login')
        return render(
            request,
            'home.html',
            context={
                'user': user,
            }
        )


@method_decorator([csrf_exempt, handle_exception],
                  name='dispatch')
class SignupView(View):
    def _create_user_from_json(self, data: dict):
        name = data.get('name')
        email = data.get('email')
        password = data.get('password')

        validate_none_empty(name, "name")
        validate_none_empty(email, "email")
        validate_none_empty(password, "password")
        validate_password(password)

        if SiteUser.objects.filter(email=email).exists():
            raise ConflictError(f'User with email {email} already exists')

        password_hashed = hash256(password)
        _user = SiteUser(
            name=name,
            email=email,
            password=password_hashed,
        )
        _user.save()

        return _user

    def get(self, request):
        user = _fetch_user_in_session(request)
        if user:
            return redirect('social_media_app:home')
        return render(
            request,
            'signup.html',
            context={
                'user': user,
            }
        )

    def post(self, request):
        data = json.loads(request.body)

        _user = self._create_user_from_json(data)

        _add_user_in_session(request, _user.id)

        return JsonResponse(RESPONSE_OK)


@method_decorator([csrf_exempt, handle_exception],
                  name='dispatch')
class LoginView(View):

    def get(self, request):
        user = _fetch_user_in_session(request)
        if user:
            return redirect('social_media_app:home')
        return render(
            request,
            'login.html',
            context={
                'user': user,
            }
        )

    def post(self, request):
        data = json.loads(request.body)

        email = data.get('email')
        password = data.get('password')

        validate_none_empty(email, 'email')
        validate_none_empty(password, 'password')

        if not SiteUser.objects.filter(email=email).exists():
            raise NotFoundError(f'User with email {email} does not exist')

        _user = SiteUser.objects.get(email=email)

        password_hashed = hash256(password)
        if _user.password != password_hashed:
            raise UnAuthorizedError(f'Invalid password')

        _add_user_in_session(request, _user.id)

        return JsonResponse(RESPONSE_OK)


@method_decorator([csrf_exempt, handle_exception],
                  name='dispatch')
class LogoutView(View):
    def get(self, request):
        _remove_user_from_session(request)
        return redirect('social_media_app:login')


@method_decorator([csrf_exempt, handle_exception],
                  name='dispatch')
class FindPeopleView(View):

    def _get_user_data(self, u: SiteUser, current_user: SiteUser):
        is_already_connected = Connection.objects.filter(
            Q(user1=u, user2=current_user) |
            Q(user1=current_user, user2=u)
        ).exists()
        is_connection_request_by_current_user = ConnectionRequest.objects.filter(
            from_user=current_user,
            to_user=u,
        ).exists()
        is_connection_request_by_other_user = ConnectionRequest.objects.filter(
            from_user=u,
            to_user=current_user,
        ).exists()

        return {
            'name': u.name,
            'email': u.email,
            'is_already_connected': is_already_connected,
            'is_connection_request_by_current_user': is_connection_request_by_current_user,
            'is_connection_request_by_other_user': is_connection_request_by_other_user,
        }

    def _find_people(self, search_term: str, current_user: SiteUser):
        return SiteUser.objects.filter(
            Q(
                Q(name__icontains=search_term) |
                Q(email__icontains=search_term)
            ) &
            ~Q(id=current_user.id)
        )

    def post(self, request):
        data = json.loads(request.body)

        search_term = data.get('searchTerm')

        user = _fetch_user_in_session(request)
        people = self._find_people(search_term, user)

        people_data = [self._get_user_data(u, user) for u in people]

        return JsonResponse(people_data, safe=False)


@method_decorator([csrf_exempt, handle_exception],
                  name='dispatch')
class ConnectionActionView(View):

    def _get_user_by_email(self, email_id: str):
        filtered_users = SiteUser.objects.filter(email=email_id)

        if not filtered_users.exists():
            raise NotFoundError(f'user not found with email id {email_id}')

        return filtered_users.first()

    def post(self, request):
        data = json.loads(request.body)

        to_user_email = data.get('toEmail')
        action = data.get('action')

        validate_none_empty(to_user_email, "Email")

        user = _fetch_user_in_session(request, suppress_not_found=False)
        to_user = self._get_user_by_email(to_user_email)

        return JsonResponse(RESPONSE_OK)
