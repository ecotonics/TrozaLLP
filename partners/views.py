from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.db.models import Sum, F
from decimal import Decimal
from django.db.models.functions import Coalesce, Greatest

from investment.models import Investment, Expense
from partners.models import Partner

# --------------------------------------------------
# LOGIN
# --------------------------------------------------
def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        messages.error(request, 'Invalid username or password.')

    return render(request, 'auth/login.html')

# --------------------------------------------------
# LOGOUT
# --------------------------------------------------
@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------
@login_required
def dashboard(request):
    investments = Investment.objects.select_related('partner').order_by('-date')
    partner_objects = Partner.objects.all()

    partners = partner_objects.annotate(
        invested=Coalesce(Sum('investment__amount'), Decimal('0'))
    ).annotate(
        remaining=F('investment_amount') - F('invested')
    )

    investment = partner_objects.aggregate(total=Coalesce(Sum('investment_amount'), Decimal('0')))['total']
    invested = investments.aggregate(total=Coalesce(Sum('amount'), Decimal('0')))['total']
    remaining = investment - invested

    expenses = Expense.objects.aggregate(total=Coalesce(Sum('amount'), Decimal('0')))['total']
    balance = invested - expenses

    stats = {
        'investment': investment,
        'invested': invested,
        'remaining': remaining,
        'expenses': expenses,
        'balance': balance,
    }

    context = {
        'stats': stats,
        'partners': partners,
    }
    return render(request, 'partners/dashboard.html', context)