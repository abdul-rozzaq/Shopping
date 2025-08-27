from django.urls import path


from .views import GetMeAPIView, LoginAPIView, LogoutView, RefreshTokenAPIView, RegisterAPIView, logout_view


urlpatterns = [
    path("me/", GetMeAPIView.as_view(), name="get-me"),
    path("login/", LoginAPIView.as_view(), name="login"),
    path("refresh/", RefreshTokenAPIView.as_view(), name="refresh-token"),
    path("register/", RegisterAPIView.as_view(), name="sign-up"),
    path("logout/", LogoutView.as_view(), name="logout-token"),
    path("session-logout/", logout_view, name="logout-session"),
]
