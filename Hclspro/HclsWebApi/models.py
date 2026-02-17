from django.db import models



# =====================================================
# AdminType Table
# =====================================================
class AdminType(models.Model):

    AdminTypeId = models.AutoField(primary_key=True)
    Name = models.CharField(max_length=50)
    Description = models.CharField(max_length=255)

    def __str__(self):
        return self.Name


# =====================================================
# Admins Table
# =====================================================
class Admins(models.Model):

    AdminId = models.AutoField(primary_key=True)

    Name = models.CharField(max_length=100)

    GENDER_CHOICES = (
        ('Male', 'Male'),
        ('Female', 'Female'),
    )
    Gender = models.CharField(max_length=10, choices=GENDER_CHOICES)

    Password = models.CharField(max_length=255)
    Phone = models.CharField(max_length=15)
    Email = models.EmailField(unique=True)
    Address = models.CharField(max_length=255)

    AdminTypeId = models.ForeignKey(
        AdminType,
        on_delete=models.CASCADE,
        db_column="AdminTypeId"
    )

    def __str__(self):
        return self.Name


# =====================================================
# Department Table
# =====================================================
class Department(models.Model):
    DeptNo = models.AutoField(primary_key=True)
    Dname = models.CharField(max_length=100)

    def __str__(self):
        return self.Dname


# =====================================================
# Employee Table
# =====================================================
class Employee(models.Model):

    EmpId = models.AutoField(primary_key=True)

    Name = models.CharField(max_length=100)

    GENDER_CHOICES = (
        ('Male', 'Male'),
        ('Female', 'Female'),
    )
    Gender = models.CharField(max_length=10, choices=GENDER_CHOICES)

    Password = models.CharField(max_length=255)
    Email = models.EmailField(unique=True)

    Salary = models.DecimalField(max_digits=10, decimal_places=2)
    Address = models.CharField(max_length=255)

    IsActive = models.BooleanField(default=True)
    IsLogged = models.BooleanField(default=False)

    DeptNo = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        db_column="DeptNo"
    )

    def __str__(self):
        return self.Name


# =====================================================
# Doctor Table (Employee subset)
# =====================================================
class Doctor(models.Model):

    EmpId = models.OneToOneField(
        Employee,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column="EmpId"
    )

    Specialization = models.CharField(max_length=150)

    def __str__(self):
        return f"Dr. {self.EmpId.Name}"


# =====================================================
# Patient Table
# =====================================================
class Patient(models.Model):

    PatientId = models.AutoField(primary_key=True)

    Name = models.CharField(max_length=100)
    Age = models.IntegerField()
    Gender = models.CharField(max_length=10)

    Phone = models.CharField(max_length=15)
    Email = models.EmailField()

    # Receptionist (Employee)
    RecId = models.ForeignKey(
        Employee,
        on_delete=models.SET_NULL,
        null=True,
        related_name="received_patients",
        db_column="RecId"
    )

    # Helper (Employee)
    HelperId = models.ForeignKey(
        Employee,
        on_delete=models.SET_NULL,
        null=True,
        related_name="assisted_patients",
        db_column="HelperId"
    )

    # Doctor
    DoctorId = models.ForeignKey(
        Doctor,
        on_delete=models.SET_NULL,
        null=True,
        db_column="DoctorId"
    )

    Prescription = models.TextField()

    EnterDateTime = models.DateTimeField()
    CompletedDateTime = models.DateTimeField(null=True, blank=True)

    Medicine = models.CharField(max_length=255)
    Bill = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.Name