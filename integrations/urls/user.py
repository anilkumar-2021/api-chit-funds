from django.contrib import admin
from django.urls import path
from integrations.views.users import (CreateUser)

urlpatterns = [
    path('user/create', CreateUser.as_view())
]
