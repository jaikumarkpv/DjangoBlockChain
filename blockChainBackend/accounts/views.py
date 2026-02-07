from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from certificates.web3_service import CONTRACT_ADDRESS

from certificates.utils import api_response
from accounts.models import User
from certificates.models import Certificate
from .serializers import UserCreateSerializer
from .permissions import IsAdmin
# Create your views here.

class CreateUserView(APIView):
    permission_classes = [IsAdmin]

    def post(self, request):
        serializer = UserCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    
class AdminDashboardView(APIView):
    permission_classes = [IsAdmin]

    def get(self, request):
        total_universities = User.objects.filter(role="university").count()
        total_certificates = Certificate.objects.count()

        recent_certificates = Certificate.objects.order_by("-created_at")[:5]

        data = {
            "total_universities": total_universities,
            "total_certificates": total_certificates,
            "recent_activity": [
                {
                    "cert_id": c.cert_id,
                    "issuer": c.issuer.username,
                    "created_at": c.created_at
                } for c in recent_certificates
            ]
        }

        return Response(api_response(data=data))

class UniversityListView(APIView):
    permission_classes = [IsAdmin]

    def get(self, request):
        universities = User.objects.filter(role="university")

        data = []
        for uni in universities:
            issue_count = Certificate.objects.filter(issuer=uni).count()
            data.append({
                "id": uni.id,
                "username": uni.username,
                "wallet_address": uni.wallet_address,
                "issued_count": issue_count
            })

        return Response(api_response(data=data))



class ContractInfoView(APIView):
    permission_classes = [IsAdmin]

    def get(self, request):
        universities = User.objects.filter(role="university")

        data = {
            "contract_address": CONTRACT_ADDRESS,
            "total_universities": universities.count(),
            "registered_wallets": [
                u.wallet_address for u in universities if u.wallet_address
            ]
        }

        return Response(api_response(data=data))
