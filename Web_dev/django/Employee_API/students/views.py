from django.http import HttpResponse
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import APIView
from .serializers import StudentSerializers
from .models import Students


class StudentListCreateAPIView(APIView):

    def get(self, request):

        Studentss = Students.objects.all()

        serializer = StudentSerializers(Studentss, many=True)

        return Response(serializer.data)


    def post(self, request):

        serializer = StudentSerializers(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
        
        

class StudentsDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return Students.objects.get(id=pk)
        except Students.DoesNotExist:
            return None

    def put(self, request, pk):

        Students = self.get_object(pk)

        if Students is None:
            return Response(
                {"error": "Students not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = StudentSerializers(Students, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):

        Students = self.get_object(pk)

        if Students is None:
            return Response(
                {"error": "Students not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = StudentSerializers(
            Students,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):

        Students = self.get_object(pk)

        if Students is None:
            return Response(
                {"error": "Students not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        Students.delete()

        return Response(
            {"message": "Students deleted successfully"},
            status=status.HTTP_200_OK
        )

