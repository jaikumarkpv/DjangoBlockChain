from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from accounts.permissions import IsUniversity, IsVerifier
from .models import Certificate
from .utils import sha256_bytes, generate_meta_hash, derive_cert_id, api_response
from .web3_service import contract
from accounts.permissions import IsVerifier

# Create your views here.

class IssueCertificateView(APIView):
    permission_classes = [IsUniversity]

    def post(self, request):
        pdf = request.FILES.get("pdf")
        name = request.data.get("name")
        reg_no = request.data.get("reg_no")
        course = request.data.get("course")
        year = request.data.get("year")

        pdf_bytes = pdf.read()
        pdf_hash = sha256_bytes(pdf_bytes)

        meta_hash = generate_meta_hash(name, reg_no, course, year, pdf_hash)

        cert_id = derive_cert_id(pdf_hash)

        Certificate.objects.create(
            issuer=request.user,
            name=name,
            reg_no=reg_no,
            course=course,
            year=year,
            pdf_file=pdf,
            pdf_hash=pdf_hash,
            meta_hash=meta_hash,
            cert_id=cert_id
        )

        return Response(
            {
                "cert_id":cert_id,
                "pdf_hash":pdf_hash,
                "meta_hash":meta_hash
            }, status=status.HTTP_201_CREATED)
    
class VerifyUploadView(APIView):
    permission_classes = [IsVerifier]

    def post(self, request):
        pdf = request.FILES.get("pdf")
        pdf_hash = sha256_bytes(pdf.read())

        result = contract.functions.getCertificateByPdfHash(pdf_hash).call()

        exists = result[0]

        if not exists:
            return Response({"status":"INVALID"})
        
        issuer_wallet = result[1]
        meta_hash_chain = result[4]
        issued_at = result[5]
        revoked = result[6]

        cert = Certificate.objects.filter(pdf_hash=pdf_hash).first()

        if revoked:
            return Response({"status":"REVOKED"})
        
        if cert.meta_hash != meta_hash_chain:
            return Response({"status":"METADATA_TAMPERED"})
        
        return Response(
            {
                "status":"VALID",
                "issuer_wallet":issuer_wallet,
                "issuer_name":cert.issuer.username,
                "issued_at":issued_at,
                "cert_id":cert.cert_id,

            }
        )
    



class RevokeCertificateView(APIView):
    permission_classes = [IsUniversity]

    def post(self, request):
        pdf_hash = request.data.get("pdf_hash")
        result = contract.functions.getCertificateByPdfHash(pdf_hash).call()

        if not result[0]:
            return Response({"error":"Not found"},status=404)
        
        return Response({"message":"Revocation must be signed via wallet"})
    
class IssuanceHistoryView(APIView):
    permission_classes = [IsUniversity]

    def get(self, request):
        certs = Certificate.objects.filter(issuer=request.user).order_by("-created_at")

        data = [
            {
                "cert_id": c.cert_id,
                "student_name": c.name,
                "created_at": c.created_at,
                "pdf_hash": c.pdf_hash
            }
            for c in certs
        ]

        return Response(api_response(data=data))
    


class VerifyByCertIdView(APIView):
    permission_classes = [IsVerifier]

    def get(self, request, cert_id):
        result = contract.functions.getCertificateByCertId(cert_id.encode()).call()

        exists = result[0]
        if not exists:
            return Response(api_response(success=False, error="INVALID"))

        pdf_hash = result[1]
        issuer_wallet = result[2]
        meta_hash = result[3]
        issued_at = result[4]
        revoked = result[5]

        cert = Certificate.objects.filter(cert_id=cert_id).first()

        if revoked:
            status = "REVOKED"
        elif cert and cert.meta_hash != meta_hash:
            status = "METADATA_TAMPERED"
        else:
            status = "VALID"

        data = {
            "status": status,
            "issuer_wallet": issuer_wallet,
            "issuer_name": cert.issuer.username if cert else None,
            "issued_at": issued_at,
            "cert_id": cert_id
        }

        return Response(api_response(data=data))
class RevokeStatusView(APIView):
    permission_classes = [IsUniversity]

    def get(self, request):
        pdf_hash = request.query_params.get("pdf_hash")
        result = contract.functions.getCertificateByPdfHash(pdf_hash).call()

        if not result[0]:
            return Response(api_response(success=False, error="NOT_FOUND"))

        return Response(api_response(data={
            "revoked": result[6]
        }))
