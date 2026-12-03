from django.urls import path
from investment import views

urlpatterns = [
    path('investments/add/', views.add_investment, name='add-investment'),
    path('investments/edit/<int:investment_id>/', views.edit_investment, name='edit-investment'),
    path('investments/delete/<int:investment_id>/', views.delete_investment, name='delete-investment'),
]