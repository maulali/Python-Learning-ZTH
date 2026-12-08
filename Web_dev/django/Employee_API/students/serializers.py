from rest_framework.response import Response
from .models import Students
from rest_framework import serializers



class StudentSerializers(serializers.ModelSerializer):
    
    class Meta:
        model = Students
        fields = "__all__"
        
        
        
        