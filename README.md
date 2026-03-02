1. Modelo de Datos (models.py)

Se ha definido una entidad denominada Contacto, encargada de la persistencia de información enviada por los usuarios.

    Campos: Almacena de forma estructurada el nombre (CharField), correo (EmailField) y el mensaje (TextField).

    Representación: Utiliza el método __str__ para facilitar la identificación de los registros en la interfaz administrativa a través del nombre del contacto.

2. Lógica de Negocio y Control de Acceso (views.py)

El sistema implementa dos metodologías para la gestión de peticiones:

    Vistas Basadas en Funciones (FBV):

        register: Gestiona el alta de nuevos usuarios utilizando UserCreationForm y realiza el inicio de sesión automático tras un registro exitoso.

        landing y dashboard: Ambas funciones integran el procesamiento de un formulario de contacto (ContactoForm). Validan los datos mediante el método is_valid() y realizan la inserción en la base de datos utilizando el ORM de Django (Contacto.objects.create).

    Vistas Basadas en Clases (CBV) y Mixins: * Se utilizan LoginRequiredMixin y PermissionRequiredMixin para estandarizar la seguridad. Estas clases aseguran que solo usuarios autenticados o con permisos específicos (como auth.view_user) puedan acceder a recursos críticos.

3. Sistema de Enrutamiento (urls.py)

El archivo de configuración de URLs establece la jerarquía de navegación del sitio:

    Gestión de Sesiones: Utiliza las vistas integradas de Django (auth_views) para el login y logout.

    Seguridad y Redirección: Incluye un manejador de rutas residuales (<path:anything>) que redirige cualquier URL no definida a la raíz del sitio, mejorando la experiencia de usuario y evitando errores 404.

    Modularidad: Implementa include para desacoplar las rutas del módulo de contacto, siguiendo las mejores prácticas de escalabilidad.

4. Seguridad y Validaciones

    Protección de Rutas: Se aplican decoradores como @login_required y @permission_required para restringir el acceso a funciones específicas de la vista.

    Integridad de Datos: La validación de formularios se realiza en el servidor antes de cualquier operación de escritura en la base de datos, asegurando que la información de contacto cumpla con los formatos requeridos.






# Objetivos

Implementar el mecanismo de autenticación de usuarios utilizando el modelo **Login/Logout** disponible en Django y gestionar el control de acceso a los recursos de un aplicativo web utilizando el modelo de autorización y permisos.

---

# Instrucciones

En todo sistema o software es importante gestionar la capa de seguridad de nuestro proyecto.  

Los estudiantes deberán realizar la implementación de un sistema de autenticación utilizando el modelo de **Login/Logout** disponible en Django.

Es importante que el desarrollo del sistema de autenticación abarque los siguientes conceptos:

- Controlar los accesos del sistema
- Utilizar las tablas del modelo **Auth**
- Manejo de autorización y permisos
- Redireccionamiento de accesos no autorizados
- `LoginRequiredMixin`
- `PermissionRequiredMixin`

El estudiante debe generar un nuevo proyecto llamado:
seguridad_acceso_django
para realizar la actividad, con sus respectivos ambientes y componentes.