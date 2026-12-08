from functools import partial

from django.shortcuts import render
from yaml import serialize

from Web_dev.django.Employee_API import employess
from .models import Employee
from .serializers import EmployeeSerializer
from django.http import HttpResponse
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response


# Create your views here.

@api_view(['GET'])
def employee_list(request):
    
    employees = Employee.objects.all()
    serializer = EmployeeSerializer(employees,many=True)
    
    return Response(serializer.data,status=status.HTTP_200_OK)

    

@api_view(['GET','POST'])

def insert_employee(request):
    
    serializers = EmployeeSerializer(data=request.data)
    
    
    if serializers.is_valid():
        serializers.save()
        
        return Response(serializers.data,status=status.HTTP_201_CREATED)
    
    return Response(
        serializers.errors,
        status= status.HTTP_400_BAD_REQUEST
        
    )
    
    
    

@api_view(['PUT'])
def employee_update(request, pk):

    try:
        employee = Employee.objects.get(id=pk)
    except Employee.DoesNotExist:
        return Response(
            {"error": "Employee not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = EmployeeSerializer(employee, data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['PATCH'])
def employee_partial_update(request, pk):

    try:
        employee = Employee.objects.get(id=pk)
    except Employee.DoesNotExist:
        return Response(
            {"error": "Employee not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = EmployeeSerializer(
        employee,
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


@api_view(['DELETE'])
def employee_delete(request, pk):

    try:
        employee = Employee.objects.get(id=pk)
    except Employee.DoesNotExist:
        return Response(
            {"error": "Employee not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    employee.delete()

    return Response(
        {"message": "Employee deleted successfully"},
        status=status.HTTP_200_OK
    )
