from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from partners.models import Partner
from investment.models import Investment, Expense

# --------------------------------------------------
# LIST INVESTMENTS
# --------------------------------------------------
@login_required
def list_investments(request):
    investments = Investment.objects.select_related('partner').order_by('-date')
    context = {
        'investments': investments
    }
    return render(request, 'investments/list.html', context)

# --------------------------------------------------
# ADD INVESTMENT
# --------------------------------------------------
@login_required
def add_investment(request):
    partners = Partner.objects.all()

    if request.method == 'POST':
        partner_id = request.POST.get('partner')
        amount = request.POST.get('amount')
        date = request.POST.get('date')
        description = request.POST.get('description')

        try:
            partner = Partner.objects.get(id=partner_id)
            Investment.objects.create(
                partner=partner,
                amount=amount,
                date=date,
                description=description
            )
            messages.success(request, 'Investment added successfully.')
            return redirect('dashboard')
        except Exception as e:
            messages.error(request, 'Error occurred while adding investment.')
            return redirect('add_investment')

    context = {
        'partners': partners
    }
    return render(request, 'investments/form.html', context)

# --------------------------------------------------
# EDIT INVESTMENT
# --------------------------------------------------
@login_required
def edit_investment(request, investment_id):
    investment = Investment.objects.get(id=investment_id)
    partners = Partner.objects.all()

    if request.method == 'POST':
        partner_id = request.POST.get('partner')
        partner = Partner.objects.get(id=partner_id)

        try:
            investment.partner = partner
            investment.amount = request.POST.get('amount')
            investment.date =  request.POST.get('date')
            investment.description = request.POST.get('description')
            investment.save()
            messages.success(request, 'Investment updated successfully.')
            return redirect('dashboard')
        
        except Exception as e:
            messages.error(request, 'Error occurred while updating investment.')
            return redirect('edit_investment', investment_id=investment_id)

    context = {
        'investment': investment,
        'partners': partners
    }
    return render(request, 'investments/form.html', context)

# --------------------------------------------------
# DELETE INVESTMENT
# --------------------------------------------------
@login_required
def delete_investment(request, investment_id):
    try:
        investment = Investment.objects.get(id=investment_id)
        investment.delete()
        messages.success(request, 'Investment deleted successfully.')
        return redirect('list-investments')
    except Exception as e:
        messages.error(request, 'Error occurred while deleting investment.')
        return redirect('list-investments')

# --------------------------------------------------
# LIST EXPENSES
# --------------------------------------------------
@login_required
def list_expenses(request):
    expenses = Expense.objects.order_by('-date')
    context = {
        'expenses': expenses
    }
    return render(request, 'expenses/list.html', context)

# --------------------------------------------------
# ADD EXPENSE
# --------------------------------------------------
@login_required
def add_expense(request):
    if request.method == 'POST':
        category = request.POST.get('category')
        amount = request.POST.get('amount')
        date = request.POST.get('date')
        description = request.POST.get('description')

        try:
            Expense.objects.create(
                category=category,
                amount=amount,
                date=date,
                description=description
            )
            messages.success(request, 'Expense added successfully.')
            return redirect('list-expenses')
        except Exception as e:
            messages.error(request, 'Error occurred while adding expense.')
            return redirect('add-expense')

    return render(request, 'expenses/form.html')

# --------------------------------------------------
# EDIT EXPENSE
# --------------------------------------------------
@login_required
def edit_expense(request, expense_id):
    expense = Expense.objects.get(id=expense_id)

    if request.method == 'POST':
        try:
            expense.category = request.POST.get('category')
            expense.amount = request.POST.get('amount')
            expense.date = request.POST.get('date')
            expense.description = request.POST.get('description')
            expense.save()
            messages.success(request, 'Expense updated successfully.')
            return redirect('list-expenses')
        except Exception as e:
            messages.error(request, 'Error occurred while updating expense.')
            return redirect('edit-expense', expense_id=expense_id)

    context = {
        'expense': expense
    }
    return render(request, 'expenses/form.html', context)

# --------------------------------------------------
# DELETE EXPENSE
# --------------------------------------------------
@login_required
def delete_expense(request, expense_id):
    try:
        expense = Expense.objects.get(id=expense_id)
        expense.delete()
        messages.success(request, 'Expense deleted successfully.')
        return redirect('list-expenses')
    except Exception as e:
        messages.error(request, 'Error occurred while deleting expense.')
        return redirect('list-expenses')