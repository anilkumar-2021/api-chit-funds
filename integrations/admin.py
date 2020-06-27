from django.contrib import admin
from integrations.models import (ChitFund, User, ChitUsers, ChitPayments)

# Register your models here.

admin.site.register(ChitFund)
admin.site.register(User)
admin.site.register(ChitUsers)
admin.site.register(ChitPayments)

