from django.http import Http404, HttpResponse, HttpResponseRedirect
from django.shortcuts import redirect, render
from django.template import loader
from django.urls import reverse
from .models import Material

def inicio(request):
    return render(request, 'inicio.html')
  
def sustentabilidad(request):
    return render(request, 'sustentabilidad.html')
def indexM(request):
  materiales = Material.objects.all().values()
  template = loader.get_template('indexM.html')
  context = {
    'materiales': materiales,
  }
  return HttpResponse(template.render(context, request))

def addM(request):
  template = loader.get_template('addMATERIALES.html')
  return HttpResponse(template.render({}, request))


# ...existing code...

def addrecordM(request):
    if request.method == "POST":
        descripcion= request.POST['descripcion']
        proceso= request.POST['proceso']
      
        member=Material(
            descripcion=descripcion,
            proceso=proceso,
        )
        member.save()
        return redirect('/reciclados/indexM')


# ...existing code...
def delete(request, idMaterial):
    try:
        material = Material.objects.get(idMaterial=idMaterial)
        material.delete()
    except Material.DoesNotExist:
        raise Http404("Material no encontrado")
    return HttpResponseRedirect(reverse('reciclados:indexM'))



def updateM(request, idMaterial):
  material = Material.objects.get(idMaterial=idMaterial)
  template = loader.get_template('updateMATERIALES.html')
  context = {  'material': material,  }
  return HttpResponse(template.render(context, request))

# ...existing code...
def updaterecordM(request, idMaterial):
    if request.method == "POST":
        descripcion = request.POST['descripcion']
        proceso = request.POST['proceso']
        material = Material.objects.get(idMaterial=idMaterial)
        material.descripcion = descripcion
        material.proceso = proceso
        material.save()
        return redirect('/reciclados/indexM')








































































































