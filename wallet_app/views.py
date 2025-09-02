from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import User, Transaction
from .serializers import UserSerializer, TransactionSerializer, WalletUpdateSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from decimal import Decimal

# Create your views here.

class UserCreateAPI(APIView):

    # @swagger_auto_schema(
    #     request_body=openapi.Schema(
    #         type=openapi.TYPE_OBJECT,
    #         properties={
    #             'name': openapi.Schema(type=openapi.TYPE_STRING),
    #             'email': openapi.Schema(type=openapi.TYPE_STRING, format='email'),
    #             'phone': openapi.Schema(type=openapi.TYPE_NUMBER, description="10-digit phone number"),
    #             'wallet_balance': openapi.Schema(type=openapi.TYPE_NUMBER, format='decimal', description="Initial wallet balance")
    #         },
    #         #required=['name', 'email', 'phone']
    #     )
    # )

    @swagger_auto_schema(
        request_body=UserSerializer)
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save() 
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ListUsersAPI(APIView):
    def get(self, request):
        users = User.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class UpdateWalletAPI(APIView):

    # @swagger_auto_schema(
    #     operation_description="Update/Add balance to a user's wallet",
    #     request_body=openapi.Schema(
    #         type=openapi.TYPE_OBJECT,
    #         properties={
    #             'amount': openapi.Schema(
    #                 type=openapi.TYPE_NUMBER,
    #                 format='decimal',
    #                 description="Amount to add to the wallet"
    #             ),
    #         },
    #         required=['amount']
    #     )
    # )

    @swagger_auto_schema(
        request_body=WalletUpdateSerializer)
    def put(self, request, user_id):
        try:
            user = User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return Response({'detail': 'User not found'}, status=status.HTTP_404_NOT_FOUND)

        serializer = WalletUpdateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        amount = serializer.validated_data['amount']
        user.wallet_balance += amount
        user.save()
        Transaction.objects.create(user=user, amount=amount)
        return Response({'message': 'Wallet updated successfully', 'new_balance': user.wallet_balance})
    
class FetchTransactionsAPI(APIView):
    def get(self, request, user_id):
        try:
            user = User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return Response({'detail': 'User not found'}, status=status.HTTP_404_NOT_FOUND)
        transactions = Transaction.objects.filter(user=user)
        serializer = TransactionSerializer(transactions, many=True)
        return Response(serializer.data)
    
