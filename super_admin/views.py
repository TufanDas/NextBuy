from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from django.shortcuts import render
from django.views import View

class ManageAdminView(View):

    def get(self, request):
        return render(request, 'admin_user/admin_home.html')
