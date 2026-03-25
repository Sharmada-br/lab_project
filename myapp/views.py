from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
from .models import Student
import json
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Student
from .serializers import StudentSerializer


@api_view(['GET', 'POST'])
def student_list(request):

    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Student created"})
        return Response(serializer.errors)


def home(request):
    return JsonResponse({"message": "Welcome to Student API"})


# GET all students
def get_students(request):
    try:
        students = list(Student.objects.values())
        return JsonResponse(students, safe=False)
    except Exception as e:
        return JsonResponse({"error": str(e)})


# POST create student
@csrf_exempt
def create_student(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            Student.objects.create(
                name=data['name'],
                age=data['age'],
                course=data['course']
            )

            return JsonResponse({"message": "Student created successfully"})

        except KeyError:
            return JsonResponse({"error": "Missing fields"})
        except Exception as e:
            return JsonResponse({"error": str(e)})


# HTML view
def students(request):
    mystudents = Student.objects.all()
    return render(request, "students.html", {"mystudents": mystudents})


# PATCH update
@csrf_exempt
def patch_student(request, id):
    if request.method == "PATCH":
        try:
            student = Student.objects.get(id=id)
            data = json.loads(request.body)

            student.name = data.get('name', student.name)
            student.age = data.get('age', student.age)
            student.course = data.get('course', student.course)

            student.save()

            return JsonResponse({"message": "Student updated successfully"})

        except Student.DoesNotExist:
            return JsonResponse({"error": "Student not found"})
        except Exception as e:
            return JsonResponse({"error": str(e)})


# DELETE
@csrf_exempt
def delete_student(request, id):
    if request.method == "DELETE":
        try:
            student = Student.objects.get(id=id)
            student.delete()
            return JsonResponse({"message": "Student deleted successfully"})
        except Student.DoesNotExist:
            return JsonResponse({"error": "Student not found"})
        except Exception as e:
            return JsonResponse({"error": str(e)})