# urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('users/create/', views.UserCreateAPI.as_view(), name="user_create"),
    path('users/', views.ListUsersAPI.as_view(), name='list_users'),
    path('wallet/update/<int:user_id>/',views.UpdateWalletAPI.as_view(), name='update_wallet'),
    path('wallet/transactions/<int:user_id>/', views.FetchTransactionsAPI.as_view(), name='fetch_transactions'),
]
