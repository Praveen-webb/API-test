from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Issue
from .serializers import IssueSerializer


# GET + POST
@api_view(['GET', 'POST'])
def issue_list(request):

    # GET all issues
    if request.method == 'GET':
        issues = Issue.objects.all()
        serializer = IssueSerializer(issues, many=True)
        return Response(serializer.data)

    # CREATE issue
    elif request.method == 'POST':
        serializer = IssueSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


# UPDATE issue status
@api_view(['PUT'])
def update_issue(request, pk):
    try:
        issue = Issue.objects.get(pk=pk)
    except Issue.DoesNotExist:
        return Response({"error": "Issue not found"}, status=404)

    serializer = IssueSerializer(issue, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)