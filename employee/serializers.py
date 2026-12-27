from rest_framework import serializers
from .models import Employee


class EmployeeSerializer(serializers.ModelSerializer):

    # 1. Name validation
    def validate_name(self, value):

        if not value.strip():
            raise serializers.ValidationError(
                "Name cannot be empty"
            )

        return value

    # 2. Salary validation
    def validate_salary(self, value):

        if value <= 0:
            raise serializers.ValidationError(
                "Salary must be greater than zero"
            )

        return value
    
    def validate(self, data):
        role = data.get(
            'role',
            getattr(self.instance, 'role', None)
        )

        salary = data.get(
            'salary',
            getattr(self.instance, 'salary', None)
        )

        if role == 'Intern' and salary is not None and salary > 25000:
            raise serializers.ValidationError(
                "Intern salary cannot exceed 25000"
            )

        return data

    # 3. Role validation
    def validate_role(self, value):

        if len(value.strip()) < 3:
            raise serializers.ValidationError(
                "Role must contain at least 3 characters"
            )

        return value

    class Meta:
        model = Employee
        fields = '__all__'