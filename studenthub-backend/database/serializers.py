from rest_framework import serializers
from .models import Subject, Resource


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = ['id', 'name', 'semester']
         


class ResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resource
        fields = [
            'id',
            'subject',
            'title',
            'resource_type',
            'file',
            'image',
            'link',
            'uploaded_at'
        ]