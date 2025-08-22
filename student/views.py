from http.client import responses

from django.core.serializers import serialize
from rest_framework.status import HTTP_400_BAD_REQUEST
from rest_framework.views import APIView
from .serializers import StudentSerializer
from student.models import Student
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

# Create your views here.

# class StudentListApiView(generics.ListAPIView):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer
class StudentListApiView(APIView):
    def get(self, request):
        students = Student.objects.all()
        serializer_data = StudentSerializer(students, many=True).data
        info = {
            'status':'All students have shown',
            'students list':serializer_data
        }
        return Response(info, status=status.HTTP_200_OK)

class StudentDeteilApiView(APIView):
    def get(self, request, pk):
        students = Student.objects.get(id=pk)
        serializer_data = StudentSerializer(students).data

        info = {
            'status':'students taken successfully',
            'students list':serializer_data
        }
        return Response(info)

class StudentUpdateApiView(APIView):
    def put(self, request, pk):
        students = get_object_or_404(Student,id=pk)
        serializer = StudentSerializer(students,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        try:
            students = Student.objects.get(id=pk)
            serializer = StudentSerializer(students, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)

        except:
            return Response({"status":"Bad Request"}, status=status.HTTP_400_BAD_REQUEST)

class StudentDeleteApiView(APIView):
    def delete(self, request, pk):
        students = get_object_or_404(Student, pk=pk)
        students.delete()
        return Response({"status":"This students deleted succsessfully"})


class StudentCreateApiView(APIView):
    def post(self, request):
        data = request.data
        serializer = StudentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            info = {
                'status':'This students is saved to database',
                'student list':data
            }
            return Response(info)

# class BookCreateApiView(APIView):
#     def post(self, request):
#         data = request.data
#         serializer = StudentSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             info = {
#                 'status':"This book is saved to database",
#                 'book info':data
#             }
#             return Response(info)


class StudentCreateApiView(APIView):
    def post(self, request):
        data = request.data
        serializer = StudentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            info = {
                'status': 'This student is saved to database',
                'student': serializer.data  # shu joyda serializer.data ishlatish yaxshiroq
            }
            return Response(info)

class StudentMixedApiView(APIView):
    def get(self, request, pk):
        student = get_object_or_404(Student, pk=pk)
        serializer = StudentSerializer(student).data
        info = {
            'status':'Query worked succesfully'
        }
        return Response(info)

    def put(self, request, pk):
        student = get_object_or_404(Student, pk=pk)
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            return Response(serializer.data)
        else:
            return Response({'status':'Your serializer has got a problem'})


    def patch(self, request, pk):
        students = get_object_or_404(Student, pk=pk)
        serializer = StudentSerializer(students, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response("status: Your serializer has got a problem")

    def delete(self, request, pk):
        students = get_object_or_404(Student, pk=pk)
        students.delete()
        return Response({'status':'This students deleted succsessfully'})
