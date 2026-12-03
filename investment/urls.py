from django.urls import path
from investment import views

urlpatterns = [
    path('investments/', views.list_investments, name='list-investments'),
    path('investments/add/', views.add_investment, name='add-investment'),
    path('investments/edit/<int:investment_id>/', views.edit_investment, name='edit-investment'),
    path('investments/delete/<int:investment_id>/', views.delete_investment, name='delete-investment'),

    path('expenses/', views.list_expenses, name='list-expenses'),
    path('expenses/add/', views.add_expense, name='add-expense'),
    path('expenses/edit/<int:expense_id>/', views.edit_expense, name='edit-expense'),
    path('expenses/delete/<int:expense_id>/', views.delete_expense, name='delete-expense'),
]