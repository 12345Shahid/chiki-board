from rest_framework import serializers
from .models import MaathMara, Thambee, KaamKaaj

class KaamKaajSerializer(serializers.ModelSerializer):
    class Meta:
        model = KaamKaaj
        fields = '__all__'

class ThambeeSerializer(serializers.ModelSerializer):
    kaams = KaamKaajSerializer(many=True, read_only=True)
    
    class Meta:
        model = Thambee
        fields = '__all__'

class MaathMaraSerializer(serializers.ModelSerializer):
    thambees = ThambeeSerializer(many=True, read_only=True)
    
    class Meta:
        model = MaathMara
        fields = '__all__'
