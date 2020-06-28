from django.contrib import admin
from django.urls import path
from integrations.views.chits import (CreateChit, GetChitFunds, UpdateChitFund, DeleteChitFund)

urlpatterns = [
    path('chit/create', CreateChit.as_view()),
    path('chit/data', GetChitFunds.as_view()),
    path('chit/update', UpdateChitFund.as_view()),
    path('chit/delete', DeleteChitFund.as_view())
]
