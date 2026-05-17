from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Client(models.Model):
    user   = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    email = models.CharField(max_length=50,blank=True)
    notes = models.TextField(max_length=150,blank=True)
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Project(models.Model):
    user   = models.ForeignKey(User, on_delete=models.CASCADE)
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='projects')
    title = models.CharField(max_length=50)
    description = models.TextField(max_length=150)

    class Status(models.TextChoices):
        ACTIVE = "A" , "Active"
        COMPLETED = "C" , "Completed",
        PENDING = "P" , "Pending"
    
    status = models.CharField(max_length=1, choices=Status.choices,default=Status.PENDING)
    budget = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    deadline = models.DateTimeField(null=True, blank=True)
    date_created = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title

class Invoice(models.Model):
    user   = models.ForeignKey(User, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='invoices')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Status(models.TextChoices):
        PAID = "P" , "Paid"
        UNPAID = "U" , "Unpaid"
    
    status = models.CharField(max_length=1, choices=Status.choices,default=Status.UNPAID)
    
    due_date = models.DateTimeField()
    date_created = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Invoice #{self.id} — {self.project.title}"