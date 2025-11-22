from django.views.generic import TemplateView
from django.views.generic.base import TemplateResponseMixin
from .models import Evaluacion,Paciente,EvaluacionFacade,PacienteFacade
from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy, reverse

class HomePageView(TemplateView):
    def get(self,request,**kwargs):
        return render(request,"index.html",context=None)
    
class HomeEvaluacionesView(TemplateView):
    def get(self,request,**kwargs):
        factory=EvaluacionFacade()
        return render(request,"evaluaciones.html",{"evaluaciones":factory.getall()})
    
class DetalleEvaluacionView(TemplateView):
    def get(self,request,**kwargs):
        id=int(kwargs["id"])
        factory=EvaluacionFacade()
        return render(request,"evaluacion.html",{"evaluacion":factory.get(id)})

class EvaluacionCreate(CreateView):
    model = Evaluacion
    template_name="./evaluacion_form.html"
    fields = "__all__"

class EvaluacionUpdate(UpdateView):
    model = Evaluacion
    template_name="./evaluacion_form.html"
    fields = "__all__"

class EvaluacionDelete(DeleteView):
    model = Evaluacion
    template_name="./evaluacion_confirm_delete.html"
    success_url= reverse_lazy("evaluaciones")

class HomePacientesView(TemplateView):
    def get(self,request,**kwargs):
        factory=PacienteFacade()
        return render(request,"pacientes.html",{"pacientes":factory.getall()})
    
class DetallePacienteView(TemplateView):
    def get(self,request,**kwargs):
        id=int(kwargs["id"])
        factory=PacienteFacade()
        return render(request,"paciente.html",{"paciente":factory.get(id)})

class PacienteCreate(CreateView):
    model = Paciente
    template_name="./paciente_form.html"
    fields = "__all__"

class PacienteUpdate(UpdateView):
    model = Paciente
    template_name="./paciente_form.html"
    fields = "__all__"

class PacienteDelete(DeleteView):
    model = Paciente
    template_name="./paciente_confirm_delete.html"
    success_url= reverse_lazy("pacientes")
