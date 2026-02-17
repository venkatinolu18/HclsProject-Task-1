from rest_framework import serializers
from .models import AdminType, Admins, Department, Employee, Doctor, Patient


# =====================================================
# AdminType Serializer
# =====================================================
class AdminTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdminType
        fields = '__all__'


# =====================================================
# Admins Serializer
# =====================================================
class AdminsSerializer(serializers.ModelSerializer):

    # show role name instead of only id (readable output)
    AdminTypeName = serializers.CharField(source="AdminTypeId.Name", read_only=True)

    class Meta:
        model = Admins
        fields = [
            'AdminId',
            'Name',
            'Gender',
            'Password',
            'Phone',
            'Email',
            'Address',
            'AdminTypeId',
            'AdminTypeName'
        ]

# =====================================================
# Department Serializer
# =====================================================
class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'


# =====================================================
# Employee Serializer
# =====================================================
class EmployeeSerializer(serializers.ModelSerializer):

    DeptName = serializers.CharField(source='DeptNo.Dname', read_only=True)

    class Meta:
        model = Employee
        fields = '__all__'


# =====================================================
# Doctor Serializer
# =====================================================
class DoctorSerializer(serializers.ModelSerializer):

    DoctorName = serializers.CharField(source='EmpId.Name', read_only=True)

    class Meta:
        model = Doctor
        fields = '__all__'


# =====================================================
# Patient Serializer
# =====================================================
class PatientSerializer(serializers.ModelSerializer):

    DoctorName = serializers.CharField(source='DoctorId.EmpId.Name', read_only=True)
    ReceptionistName = serializers.CharField(source='RecId.Name', read_only=True)
    HelperName = serializers.CharField(source='HelperId.Name', read_only=True)

    class Meta:
        model = Patient
        fields = '__all__'