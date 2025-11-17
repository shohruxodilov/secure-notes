from types import MappingProxyType
from rest_framework import viewsets, permissions, mixins, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django.db import models

from .models import Note
from .serializers import NoteSerializer
from .permissions import IsOwnerOrReadOnly, IsStaffOrOwner
from .throttles import CreateNoteScopedThrottle


# Create your views here.


class NoteViewSet(viewsets.ModelViewSet):
    queryset = Note.objects.all().order_by('-created_at')
    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]


    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:
            return Note.objects.filter(models.Q(is_public=True) | models.Q(owner=user)).distinct().order_by('-created_at')
        return Note.objects.filter(is_public=True).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def get_throttle(self):
        if self.action == 'create':
            return [CreateNoteScopedThrottle()]
        return super().get_throttle()

    @action(detail=False, methods=['GET'], permission_classes=[permissions.IsAuthenticated])
    def mine(self, request):
        qs = Note.objects.filter(owner=request.user).order_by('-created_at')
        page = self.paginate_queryset(qs)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(qs, many=True)
        return Response(serializer.data)