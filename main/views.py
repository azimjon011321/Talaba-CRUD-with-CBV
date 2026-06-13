from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

from .models import Talaba


class TalabaList(ListView):
    model = Talaba
    template_name = 'talaba_list.html'
    context_object_name = 'talabalar'


class TalabaCreate(LoginRequiredMixin, CreateView):
    model = Talaba
    fields = ['ism', 'familiya', 'guruh', 'yosh', 'faol']
    template_name = 'talaba_form.html'
    success_url = reverse_lazy('royxat')
    login_url = '/admin/login/'


class TalabaUpdate(LoginRequiredMixin, UpdateView):
    model = Talaba
    fields = ['ism', 'familiya', 'guruh', 'yosh', 'faol']
    template_name = 'talaba_form.html'
    success_url = reverse_lazy('royxat')
    login_url = '/admin/login/'


class TalabaDelete(LoginRequiredMixin, DeleteView):
    model = Talaba
    template_name = 'talaba_confirm_delete.html'
    success_url = reverse_lazy('royxat')
    login_url = '/admin/login/'