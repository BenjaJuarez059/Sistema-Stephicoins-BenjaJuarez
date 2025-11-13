from tareas import trabajoPractico

class usuario():
      def __init__(self,id,nombre,apellido,password,correo,edad):
          self.id = id
          self.nombre = nombre
          self.apellido = apellido
          self.password = password
          self.correo = correo
          self.edad = edad

class profesor(usuario):
      def __init__(self,id,nombre,apellido,password,correo,edad,especialidad):
          super().__init__(id,nombre,apellido,password,correo,edad)
          self.especialidad = especialidad
          self.email_usuario = "profenachosanchez@gmail.com"  # NUEVO: Credenciales para email
          self.email_contraseña = "nysy zbmv omgs itiz"  # NUEVO: Contraseña de aplicación

      def asignarTarea(self,estudiante,tarea):  # MODIFICADO: Agregada notificación por email
          estudiante.tareas.append(tarea)
          # Notificación por email
          from mailAutomation import EmailSender
          correo = EmailSender(self.email_usuario, self.email_contraseña)
          correo.enviar_mail(
              destinatario=estudiante.correo,
              asunto=f"Nueva tarea asignada: {tarea.descripcion}",
              mensaje=f"Hola {estudiante.nombre}, se te ha asignado la tarea '{tarea.descripcion}' con consigna: {tarea.consigna}. Fecha de entrega: {tarea.fechaEntrega}."
          )

      def chequearEntrega(self,estudiante,tarea):
          for t in estudiante.tareas:
              if t == tarea:
                  print(f"La tarea '{t.descripcion}' ha sido marcada como entregada: {t.entrega}")

      def aprobarTarea(self,estudiante,tarea):  # MODIFICADO: Corrección de acumulación de monedas y notificación por email
          for t in estudiante.tareas:
              if t == tarea:
                  estudiante.coins += tarea.valor  # MODIFICADO: Acumular en lugar de asignar
                  t.aprobado=True
                  print(f"El estudiante {estudiante.nombre} posee {estudiante.coins} monedas")
                  # Notificación por email
                  from mailAutomation import EmailSender
                  correo = EmailSender(self.email_usuario, self.email_contraseña)
                  correo.enviar_mail(
                      destinatario=estudiante.correo,
                      asunto=f"Tarea aprobada: {tarea.descripcion}",
                      mensaje=f"Hola {estudiante.nombre}, tu tarea '{tarea.descripcion}' ha sido aprobada. Has ganado {tarea.valor} monedas. Total acumulado: {estudiante.coins}."
                  )

      def visualizarBeneficios(self, estudiante):  # NUEVO: Método para visualizar beneficios
          if not estudiante.beneficios:
              print(f"El estudiante {estudiante.nombre} {estudiante.apellido} no tiene beneficios canjeados.")
          else:
              print(f"Beneficios de {estudiante.nombre} {estudiante.apellido}:")
              for beneficio in estudiante.beneficios:
                  print(f"- {beneficio.nombre} (Costo: {beneficio.costo_monedas} monedas)")
          
class estudiante(usuario):
      def __init__(self,id,nombre,apellido,password,correo,edad,curso,legajo,coins=0):
          super().__init__(id,nombre,apellido,password,correo,edad)
          self.curso = curso
          self.legajo = legajo
          self.coins = coins
          self.tareas = []  # MODIFICADO: Cambiado a lista para consistencia
          self.beneficios = []  # NUEVO: Lista para guardar beneficios canjeados

      def entregarTarea(self,tarea):
          for t in self.tareas:
              if t == tarea:
                  t.entrega = True 

      def checkearTareas(self):  # MODIFICADO: Reimplementado para visualizar todas las tareas
          if not self.tareas:
              print(f"El estudiante {self.nombre} {self.apellido} no tiene tareas asignadas.")
          else:
              print(f"Tareas de {self.nombre} {self.apellido}:")
              for tarea in self.tareas:
                  estado_entrega = "Entregada" if tarea.entrega else "No entregada"
                  estado_aprobacion = "Aprobada" if tarea.aprobado else "No aprobada"
                  print(f"- {tarea.descripcion}: {estado_entrega}, {estado_aprobacion} (Valor: {tarea.valor} monedas)")

      def canjearBeneficio(self, beneficio, profesor):  # NUEVO: Método para canjear beneficios
          beneficio.canjear(self, profesor)
  
    