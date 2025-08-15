

from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, UpdateView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.models import User, Group
from django.contrib.auth.forms import UserCreationForm

from .models import Tour, Agent



class TourList(LoginRequiredMixin, ListView):
    model = Tour
    template_name = 'tours/tour-list.html'  

    def get_queryset(self):
        
        if self.request.user.groups.filter(name__in=['Admin', 'Manager']).exists():
            return Tour.objects.all()
        
        return Tour.objects.filter(created_by=self.request.user)


class TourUpdate(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Tour
    fields = ['name', 'description', 'available_seats']
    template_name = 'tours/tour-form.html'   
    success_url = reverse_lazy('tours')

    def test_func(self):
        return (self.request.user.groups.filter(name__in=['Admin', 'Manager']).exists() 
                or self.get_object().created_by == self.request.user)


class TourCreate(LoginRequiredMixin, CreateView):
    model = Tour
    fields = ['name', 'description', 'available_seats']
    template_name = 'tours/tour-form.html'  
    success_url = reverse_lazy('tours')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)



class AgentList(LoginRequiredMixin, UserPassesTestMixin, ListView):
    model = User
    template_name = 'tours/agents-list.html'  
    context_object_name = 'agents'

    def test_func(self):
        return self.request.user.groups.filter(name__in=['Admin', 'Manager']).exists()

    def get_queryset(self):
        return User.objects.filter(groups__name='Agent')


class AgentUpdate(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = User
    fields = ['username', 'email']
    template_name = 'tours/agents-form.html'
    success_url = reverse_lazy('agents')

    def test_func(self):
        return self.request.user.groups.filter(name__in=['Admin', 'Manager']).exists()



class SignUp(CreateView):
    form_class = UserCreationForm
    template_name = 'tours/signup.html' 
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        response = super().form_valid(form)
        
        group, _ = Group.objects.get_or_create(name='Agent')
        self.object.groups.add(group)
        
        Agent.objects.create(user=self.object)
        return response
