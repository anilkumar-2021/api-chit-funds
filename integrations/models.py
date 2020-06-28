from django.db import models

# Create your models here.


class ChitFund(models.Model):
    name = models.CharField(max_length=50)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    amount = models.IntegerField(default=0)
    installmentPeriod = models.IntegerField(default=0)
    noOfInstallments = models.IntegerField(default=0)
    completed_installments = models.IntegerField(default=0)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now_add=True)


class User(models.Model):
    name = models.CharField(max_length=100)
    image = models.CharField(max_length=30)
    age = models.IntegerField()
    gender = models.CharField(max_length=5)
    mobile = models.CharField(max_length=15)
    email = models.CharField(max_length=100)
    city = models.CharField(max_length=30)
    address = models.CharField(max_length=200)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now_add=True)


class ChitUsers(models.Model):
    chit_id = models.ForeignKey(ChitFund, on_delete=models.CASCADE)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)
    total_installments = models.IntegerField()
    paid_installments = models.IntegerField()
    chit_withdrawn = models.BooleanField()
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now_add=True)


class ChitPayments(models.Model):
    chit_id = models.ForeignKey(ChitFund, on_delete=models.CASCADE)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.IntegerField()
    paid_date = models.DateTimeField()
    status = models.CharField(max_length=20, default="Success")
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now_add=True)
