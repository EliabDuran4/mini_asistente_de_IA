-- Crear base de datos
CREATE DATABASE assistant_mini_ia;
GO

USE assistant_mini_ia;
GO

-- Crear usuario de base de datos
CREATE LOGIN assistant_user WITH PASSWORD = '1234';
GO

CREATE USER assistant_user FOR LOGIN assistant_user;
GO

ALTER ROLE db_owner ADD MEMBER assistant_user;
GO

-- Crear tabla de usuarios
CREATE TABLE usuarios (
    id INT IDENTITY(1,1) PRIMARY KEY,
    nombre NVARCHAR(100) NOT NULL,
    correo NVARCHAR(120) UNIQUE NOT NULL,
    contrasena NVARCHAR(255) NOT NULL
);
GO

-- Crear tabla de conversaciones
CREATE TABLE conversaciones (
    id INT IDENTITY(1,1) PRIMARY KEY,
    mensaje_usuario NVARCHAR(MAX) NOT NULL,
    respuesta_ia NVARCHAR(MAX) NOT NULL,
    fecha DATETIME DEFAULT GETDATE(),
    usuario_id INT FOREIGN KEY REFERENCES usuarios(id)
);
GO

PRINT '✅ Base de datos, usuario y tablas creadas correctamente.';
