from django.shortcuts import get_object_or_404
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.accounts.models import User
from apps.donations.selectors.summary import get_financial_summary, get_user_donations
from apps.donations.serializers import (
    DonationSerializer,
    ExpenseCreateSerializer,
    ExpenseSerializer,
    FinancialSummarySerializer,
    OffPlatformDonationCreateSerializer,
    OnlineDonationCreateSerializer,
)
from apps.donations.services.donations import (
    create_online_donation,
    record_off_platform_donation,
)
from apps.donations.services.expenses import record_expense


class FinancialSummaryView(APIView):
    """Public aggregated financial summary (no donor identities or individual transactions)."""

    permission_classes = [permissions.AllowAny]

    def get(self, request):
        summary = get_financial_summary()
        serializer = FinancialSummarySerializer(summary)
        return Response(serializer.data, status=status.HTTP_200_OK)


class MyDonationsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        donations = get_user_donations(request.user)
        serializer = DonationSerializer(donations, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = OnlineDonationCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        donation = create_online_donation(
            donor=request.user,
            amount_rial=serializer.validated_data["amount_rial"],
            is_anonymous=serializer.validated_data["is_anonymous"],
            description=serializer.validated_data["description"],
        )
        return Response(DonationSerializer(donation).data, status=status.HTTP_201_CREATED)


class StaffOffPlatformDonationCreateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request):
        serializer = OffPlatformDonationCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        donor = None
        if data["donor_id"]:
            donor = get_object_or_404(User, id=data["donor_id"])

        donation = record_off_platform_donation(
            recorded_by=request.user,
            donor=donor,
            amount_rial=data["amount_rial"],
            is_anonymous=data["is_anonymous"],
            description=data["description"],
            paid_at=data["paid_at"],
        )
        return Response(DonationSerializer(donation).data, status=status.HTTP_201_CREATED)


class StaffExpenseCreateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request):
        serializer = ExpenseCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        expense = record_expense(
            recorded_by=request.user,
            title=data["title"],
            description=data["description"],
            amount_rial=data["amount_rial"],
            purchased_at=data["purchased_at"],
            receipt_url=data["receipt_url"],
        )
        return Response(ExpenseSerializer(expense).data, status=status.HTTP_201_CREATED)
