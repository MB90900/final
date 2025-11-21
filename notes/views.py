from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Note
from .serializers import NoteSerializer

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def notes_list(request):


#baraye liste note user ya create

#fagaht karbare loginshode dastresi dare

    if request.method == 'GET':

        notes = Note.objects.filter(user=request.user).order_by('-created')

#baraye page
        from rest_framework.pagination import PageNumberPagination
        paginator = PageNumberPagination()
        paginator.page_size = 5
        result_page = paginator.paginate_queryset(notes, request)
        serializer = NoteSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)

#yaddashte jadid bekhad bezane inja

    elif request.method == 'POST':
        serializer = NoteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data)
        return Response(serializer.errors)

@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def note_detail(request, note_id):
    note = get_object_or_404(Note, id=note_id, user=request.user)
    if request.method == 'GET':
        serializer = NoteSerializer(note)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = NoteSerializer(note, data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data)
        return Response(serializer.errors)
    elif request.method == 'DELETE':
        note.delete()
        return Response({"message": "Note deleted successfully."})