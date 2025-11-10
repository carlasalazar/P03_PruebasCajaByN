import re

class procesar_texto:

    def validar_texto(self, texto):
        """
        Valida que el texto cumpla con los requisitos básicos
        (Método original del profesor)
        """
        if texto is None:
            return False, "El texto no puede ser None"
        
        if not isinstance(texto, str):
            return False, "El texto debe ser una cadena de caracteres"    

        if len(texto.strip()) == 0:
            return False, "El texto no puede estar vacío"   

        return True, "Texto válido"

    # =========================================================================
    # MÉTODOS AÑADIDOS PARA LA PRÁCTICA DE LOGIN
    # =========================================================================

    def validar_password(self, password: str, username: str) -> (bool, str):
        """
        Valida la fortaleza de una contraseña basado en un conjunto de reglas.
        (Lógica extraída de tu login.py)
        """
        if not password:
            return False, "La contraseña no puede ser nula."
        
        # Regla: Mínimo 8 caracteres
        if len(password) < 8:
            return False, "La contraseña debe tener al menos 8 caracteres."
        
        # Regla: Debe tener una minúscula
        if not re.search(r"[a-z]", password):
            return False, "La contraseña debe tener al menos una letra minúscula."
        
        # Regla: Debe tener una mayúscula
        if not re.search(r"[A-Z]", password):
            return False, "La contraseña debe tener al menos una letra mayúscula."
        
        # Regla: Debe tener un número
        if not re.search(r"[0-9]", password):
            return False, "La contraseña debe tener al menos un número."
        
        # Regla: Debe tener un carácter especial
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            return False, "La contraseña debe tener al menos un carácter especial."
        
        # Regla: No debe contener el nombre de usuario
        if username and username in password:
            return False, "La contraseña no debe contener el nombre de usuario."
        
        return True, "Contraseña válida."


    def validar_email(self, email: str) -> (bool, str):
        """
        Valida que un string parezca un email válido.
        (Lógica basada en los requisitos de tu práctica)
        """
        if not email:
            return False, "El email no puede ser nulo."
        
        if "@" not in email:
            return False, "El email debe contener un arroba (@)."
        
        parts = email.split("@")
        
        # Validar que solo haya un @ y que haya parte de usuario y dominio
        if len(parts) != 2 or not parts[0] or not parts[1]:
            return False, "El formato del email es incorrecto."
        
        usuario, dominio = parts
        
        # Regla: Usuario mayor a 5 caracteres
        if len(usuario) <= 5:
            return False, "El nombre de usuario del email debe tener más de 5 caracteres."
            
        # Regla: Que tenga dominio (al menos un punto)
        if "." not in dominio or dominio.startswith(".") or dominio.endswith("."):
            return False, "El dominio del email no es válido."
            
        return True, "Email válido."