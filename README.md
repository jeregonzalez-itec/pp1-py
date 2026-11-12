# Encontrame API

Backend de **Encontrame**, una plataforma para facilitar la identificación y el reencuentro de mascotas mediante tags NFC y códigos QR. La API reúne la información de las mascotas y sus responsables, y permite que quien encuentre una mascota acceda a datos de contacto públicos cuando el responsable los haya habilitado.

## Funcionalidades

- Escaneo público de tags NFC y códigos QR.
- Consulta del perfil público de una mascota y registro de avisos de avistamiento.
- Gestión de usuarios, mascotas, tags NFC y veterinarias.
- Registro y autenticación de usuarios.
- Documentación de la API y verificación de estado.

## Tecnologías

Desarrollada con **Python**, **FastAPI** y **SQLModel**, con persistencia en base de datos SQL.

## Equipo

- Jeremias Gonzalez
- Malpassi Esteban
- Marcos Olguin

## Capturas

### Documentación y escaneo público

![Documentación de Encontrame API y endpoints de escaneo](docs/images/api-general.png)

### Usuarios, mascotas, tags NFC y veterinarias

![Endpoints de gestión de usuarios, mascotas, tags NFC y veterinarias](docs/images/api-recursos.png)

### Veterinarias, estado general y esquemas de datos

![Endpoints de veterinarias, estado general y esquemas de datos](docs/images/api-modelos.png)
