from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from personas.models import Persona, Domicilio


# Create your views here.
def bienvenido(request):
    no_personas = Persona.objects.count()
    #personas = Persona.objects.all()
    personas = Persona.objects.order_by('-id')
    #return HttpResponse('hola mundo desde Django')
    return render(request, 'bienvenido.html', {'no_personas':no_personas,'personas': personas}) #{'msg1':'valor mensaje 1','msg2':'moises es marisco'})

def domicilios(request):
    no_domicilios = Domicilio.objects.count()
    #personas = Persona.objects.all()
    domicilios = Domicilio.objects.order_by('-id')
    #return HttpResponse('hola mundo desde Django')
    return render(request, 'domicilio.html', {'no_domicilio':no_domicilios,'domicilios': domicilios}) #{'msg1':'valor mensaje 1','msg2':'moises es marisco'})


#def despedirse(request):
    #return HttpResponse('Despedida desde Django')

#def contacto(request):
    #return HttpResponse('Email: contacto@gmail.com, tel. 5544332211')