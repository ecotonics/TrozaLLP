from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.db.models import Sum
from decimal import Decimal
from django.db.models.functions import Coalesce, Greatest

from investment.models import Investment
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
# DASHBOARD
# --------------------------------------------------
@login_required
def dashboard(request):
    investments = Investment.objects.select_related('partner').order_by('-date')
    partner_objects = Partner.objects.all()
    total_amount = investments.aggregate(total=Coalesce(Sum('amount'), Decimal('0')))['total']
    partner_share = total_amount / partner_objects.count()

    partners = list(
        partner_objects.annotate(
            invested=Coalesce(Sum('investment__amount'), Decimal('0')),
            balance=partner_share - Coalesce(Sum('investment__amount'), Decimal('0'))
        )
    )

    stats = {
        'total_objects': investments.count(),
        'total_amount': total_amount,
        'partner_share': partner_share,
    }

    context = {
        'stats': stats,
        'partners': partners,
        'investments': investments,
    }
    return render(request, 'partners/dashboard.html', context)