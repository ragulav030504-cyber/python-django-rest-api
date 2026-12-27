from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Employee
from .serializers import EmployeeSerializer


# GET - Retrieve all employees
@api_view(['GET'])
def get_employees(request):

    employees = Employee.objects.all()

    serializer = EmployeeSerializer(employees, many=True)

    return Response(serializer.data)


# POST - Create employee
@api_view(['POST'])
def create_employee(request):

    serializer = EmployeeSerializer(data=request.data)

    if serializer.is_valid():

        serializer.save()

        return Response({
            "message": "Employee created successfully",
            "data": serializer.data
        }, status=201)

    return Response(serializer.errors, status=400)


# PUT - Update employee
# DELETE - Delete employee
# PATCH - partial Update employee
@api_view(['PUT', 'PATCH', 'DELETE'])
def update_employee(request, employee_id):

    try:
        employee = Employee.objects.get(id=employee_id)

    except Employee.DoesNotExist:
        return Response({
            "message": "Employee not found"
        }, status=404)

    # PUT operation
    if request.method == 'PUT':

        serializer = EmployeeSerializer(
            employee,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response({
                "message": "Employee updated successfully",
                "data": serializer.data
            })

        return Response(serializer.errors, status=400)

    # DELETE operation
    elif request.method == 'DELETE':

        employee.delete()

        return Response({
            "message": "Employee deleted successfully"
        }, status=200)
    #PATCH operation
    elif request.method == 'PATCH':

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response({
                "message": "Employee partially updated successfully",
                "data": serializer.data
            })

    return Response(serializer.errors, status=400)