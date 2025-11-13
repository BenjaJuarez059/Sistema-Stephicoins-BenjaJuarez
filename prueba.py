from beneficios import tutorias, puntosExtra, cambiarFecha
from usuario import profesor, estudiante
from tareas import trabajoPractico

estudiante1 = estudiante(nombre="Stefi",
                            apellido="Lopez",
                              edad=22, 
                              legajo=1234, 
                              curso="4to A", 
                              correo="estudiante@example.com",  # MODIFICADO: Asignado un correo de ejemplo para pruebas
                              password="", 
                              id=1)

profesor1 = profesor(nombre="Juan", 
                       apellido="Perez", 
                       edad=40, 
                       especialidad="Matematica", 
                       correo="profenachosanchez@gmail.com",  # MODIFICADO: Asignado correo para notificaciones
                       password="", 
                       id=1)

tarea1= trabajoPractico(consigna="esto es una consigna de Tarea1", 
                          fechaEntrega="12/10/2025", 
                          criterioEvaluacion="Hacer el trabajo Práctico")

profesor1.asignarTarea(estudiante1,tarea1)

print(estudiante1.tareas)

profesor1.chequearEntrega(estudiante1, tarea1)

estudiante1.entregarTarea(tarea1)

profesor1.chequearEntrega(estudiante1, tarea1)

  
estudiante1.checkearTareas()

 
profesor1.aprobarTarea(estudiante1, tarea1)

 
beneficio1 = cambiarFecha()
estudiante1.canjearBeneficio(beneficio1, profesor1)

beneficio2 = puntosExtra()
estudiante1.canjearBeneficio(beneficio2, profesor1)

  
profesor1.visualizarBeneficios(estudiante1)
  