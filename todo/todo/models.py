from django.db import models
from django.contrib.auth.models import User

#creating models..
class TODOO(models.Model):
    srno=models.AutoField(auto_created=True,primary_key=True)
    title=models.CharField(max_length=200)
    datetime=models.DateTimeField(auto_now_add=True)
    user=models.ForeignKey(User, on_delete=models.CASCADE)

    
