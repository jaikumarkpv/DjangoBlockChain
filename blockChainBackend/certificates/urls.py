from .views import IssueCertificateView, RevokeCertificateView, RevokeStatusView, VerifyByCertIdView, VerifyUploadView, IssuanceHistoryView
from django.urls import path

urlpatterns = [
    path('issue/',IssueCertificateView.as_view()),
    path('verify-upload/',VerifyUploadView.as_view()),
    path('revoke/',RevokeCertificateView.as_view()),
    path("history/", IssuanceHistoryView.as_view()),
    path("verify-certid/<str:cert_id>/", VerifyByCertIdView.as_view()),
    path("revoke-status/", RevokeStatusView.as_view()),

]