from django.contrib import admin
from django.urls import path
from integrations.views.chits import (CreateChit, GetChitFunds)

urlpatterns = [
    path('chit/create', CreateChit.as_view()),
    path('chit/data', GetChitFunds.as_view())
]
