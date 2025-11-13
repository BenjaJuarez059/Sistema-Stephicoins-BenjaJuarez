from mailAutomation import EmailSender  # NUEVO: Import para notificaciones por email

class beneficios:  # MODIFICADO: Agregado método canjear y atributos
      def __init__(self, nombre, costo_monedas):
          self.nombre = nombre
          self.costo_monedas = costo_monedas

      def canjear(self, estudiante, profesor):
          if estudiante.coins >= self.costo_monedas:
              estudiante.coins -= self.costo_monedas
              estudiante.beneficios.append(self)  # Agregar a lista de beneficios del estudiante
              print(f"Beneficio '{self.nombre}' canjeado por {estudiante.nombre}. Monedas restantes: {estudiante.coins}")
              # Notificación al profesor
              correo = EmailSender(profesor.email_usuario, profesor.email_contraseña)
              correo.enviar_mail(
                  destinatario=profesor.correo,
                  asunto=f"Beneficio canjeado por {estudiante.nombre}",
                  mensaje=f"El estudiante {estudiante.nombre} {estudiante.apellido} ha canjeado el beneficio '{self.nombre}' por {self.costo_monedas} monedas."
              )
          else:
              print(f"No tienes suficientes monedas para canjear '{self.nombre}'. Necesitas {self.costo_monedas}, tienes {estudiante.coins}.")

class cambiarFecha(beneficios):  # MODIFICADO: Implementación completa
      def __init__(self):
          super().__init__("Cambiar Fecha de Entrega", 50)

class puntosExtra(beneficios):  # MODIFICADO: Implementación completa
      def __init__(self):
          super().__init__("Puntos Extra", 100)

class tutorias(beneficios):  # MODIFICADO: Implementación completa
      def __init__(self):
          super().__init__("Tutorías Adicionales", 75)
  