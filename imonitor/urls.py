from django.urls import re_path,path,include,reverse
from imonitor import views

urlpatterns = [
    path("",views.HomePageView.as_view(),name="index"),
    path("evaluaciones/",views.HomeEvaluacionesView.as_view(),name="evaluaciones"),
    re_path("^evaluacion/(?P<id>\d+)/$",views.DetalleEvaluacionView.as_view(),name="evaluacion_read"),
    re_path("^evaluacion/create/$",views.EvaluacionCreate.as_view(success_url="/evaluaciones/"),name="evaluacion_create"),
    re_path("^evaluacion/(?P<pk>\d+)/update/$",views.EvaluacionUpdate.as_view(success_url="/evaluaciones/"),name="evaluacion_update"),
    re_path("^evaluacion/(?P<pk>\d+)/delete/$",views.EvaluacionDelete.as_view(success_url="/evaluaciones/"),name="evaluacion_delete"),

    path("pacientes/",views.HomePacientesView.as_view(),name="pacientes"),
    re_path("^paciente/(?P<id>\d+)/$",views.DetallePacienteView.as_view(),name="paciente_read"),
    re_path("^paciente/create/$",views.PacienteCreate.as_view(success_url="/pacientes/"),name="paciente_create"),
    re_path("^paciente/(?P<pk>\d+)/update/$",views.PacienteUpdate.as_view(success_url="/pacientes/"),name="paciente_update"),
    re_path("^paciente/(?P<pk>\d+)/delete/$",views.PacienteDelete.as_view(success_url="/pacientes/"),name="paciente_delete"),

    path("accounts/",include("accounts.urls")),
    path("accounts/",include("django.contrib.auth.urls"))
]