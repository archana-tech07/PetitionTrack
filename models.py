from django.db import models
import uuid
class Petition(models.Model):
    STATUSES=[("Received","Received"),("Allocated","Allocated"),("Under Enquiry","Under Enquiry"),("Action Taken","Action Taken"),("Disposed","Disposed")]
    petition_id=models.CharField(max_length=20,unique=True,editable=False)
    citizen_name=models.CharField(max_length=100)
    village=models.CharField(max_length=100)
    category=models.CharField(max_length=80)
    subject=models.CharField(max_length=180)
    description=models.TextField()
    assigned_official=models.CharField(max_length=100,blank=True)
    status=models.CharField(max_length=30,choices=STATUSES,default="Received")
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    def save(self,*args,**kwargs):
        if not self.petition_id: self.petition_id="PET-"+uuid.uuid4().hex[:8].upper()
        super().save(*args,**kwargs)
    def __str__(self): return f"{self.petition_id} - {self.subject}"
