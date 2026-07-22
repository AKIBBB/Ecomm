from django.shortcuts import render,redirect
from django.views import generic
from .forms import CheckoutFrom
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.http import JsonResponse 
# Create your views here.

class Checkout(LoginRequiredMixin,generic.View):
    login_url=reverse_lazy('login')
    def get(self, *args, **kwargs):
        form=CheckoutFrom()
        context={
            'form':form
        }
        return render(self.request,'order/checkout.html',context)
    
    def post(self, *args, **kwargs):
        form = CheckoutFrom(self.request.POST)
        if form.is_valid():
            data=form.cleaned_data
            return JsonResponse({
                'success': True,
                "errors": None
            })
        else:
            return JsonResponse({
                'success': False,
                "errors": dict(form.errors)
            })