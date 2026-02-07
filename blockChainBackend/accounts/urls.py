from .views import AdminDashboardView, ContractInfoView, CreateUserView, UniversityListView
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path("login/",TokenObtainPairView.as_view()),
    path("refresh/",TokenRefreshView.as_view()),
    path("create-user/",CreateUserView.as_view())
]

urlpatterns += [
    path("admin/dashboard/", AdminDashboardView.as_view()),
    path("admin/universities/", UniversityListView.as_view()),
    path("admin/contract-info/", ContractInfoView.as_view()),

]