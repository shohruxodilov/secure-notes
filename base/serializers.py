from rest_framework import serializers
from .models import Note

class NoteSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Note
        fields = ['id', 'owner', 'title', 'content', 'is_public', 'created_at', 'updated_at']
        read_only_field = ['id', 'owner', 'created_at', 'updated_at']
