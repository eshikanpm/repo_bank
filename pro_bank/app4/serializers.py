from rest_framework import serializers
from .models import Bank
class BankSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=Bank
        fields='__all__'