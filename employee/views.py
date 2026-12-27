from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def get_employees(request):

    employees = [
        {
            "id": 1,
            "name": "Rahul",
            "role": "Java Developer"
        },
        {
            "id": 2,
            "name": "Arun",
            "role": "Python Developer"
        }
    ]

    return Response(employees)

@api_view(['POST'])
def create_employee(request):

    employee = request.data

    return Response({
        "message": "Employee created successfully",
        "employee": employee
    }, status=201)

@api_view(['PUT', 'DELETE'])
def update_employee(request, employee_id):

    if request.method == 'PUT':
        return Response({
            "message": "Employee updated successfully",
            "employee_id": employee_id,
            "updated_data": request.data
        })

    elif request.method == 'DELETE':
        return Response({
            "message": "Employee deleted successfully",
            "employee_id": employee_id
        })