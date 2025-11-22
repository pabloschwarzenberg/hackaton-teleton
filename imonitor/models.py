from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
	rut=models.CharField(max_length=10)

class Paciente(models.Model):
	rut=models.CharField(max_length=10)
	nombre=models.CharField(max_length=30)

class Evaluacion(models.Model):
	paciente = models.ForeignKey(Paciente,on_delete=models.CASCADE)
	fecha=models.DateTimeField(auto_now=True)
	parametro1=models.CharField(max_length=20)
	valor1=models.FloatField()
	parametro2=models.CharField(max_length=20)
	valor2=models.FloatField()

class PacienteFacade:
	def __init__(self):
		self.factory=Paciente.objects

	def getall(self):
		return self.factory.all()

	def get(self,id):
		return self.factory.get(id=id)
		

class EvaluacionFacade:
	def __init__(self):
		self.factory=Evaluacion.objects

	def getall(self):
		return self.factory.all()

	def get(self,id):
		return self.factory.get(id=id)