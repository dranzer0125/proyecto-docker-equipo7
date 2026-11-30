CREATE TABLE IF NOT EXISTS productos (
    referencia VARCHAR(30) PRIMARY KEY,
    nombre_comercial VARCHAR(100) NOT NULL,
    descripcion VARCHAR(255),
    precio DECIMAL(10,2) NOT NULL
);
