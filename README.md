# KFC Order Management System - Backend (30% Avance)

## 📋 Descripción

Sistema serverless de gestión de pedidos para KFC implementado con AWS Lambda, DynamoDB, EventBridge y Step Functions.

**Estado Actual:** 30% - Backend Base (Enero 2025)

## 🏗️ Arquitectura

### Componentes Principales

- **API Gateway**: Punto de entrada para todas las APIs REST
- **Lambda Functions**: Handlers para cada operación
- **DynamoDB**: Almacenamiento de datos (Usuarios, Productos, Pedidos, Tenants)
- **EventBridge**: Sistema de eventos para el workflow
- **S3**: Almacenamiento de archivos
- **IAM**: Control de acceso

### Microservicios (30%)

1. **Autenticación y Usuarios**
   - Login/Register
   - Gestión de usuarios (CRUD)
   - Control de roles (customer, admin, cook, dispatcher, delivery)

2. **Productos**
   - Crear, listar, actualizar, eliminar productos
   - Categorización
   - Control de inventario

3. **Pedidos**
   - Crear pedidos
   - Actualizar estado
   - Listar pedidos
   - Eventos de pedidos

## 📂 Estructura del Proyecto

```
KFC/
├── serverless.yml              # Configuración de despliegue
├── requirements.txt            # Dependencias Python
├── .env.example               # Variables de entorno
├── README.md
└── src/
    ├── handlers/              # Lambda functions
    │   ├── auth.py           # Login y Registro
    │   ├── users.py          # CRUD de Usuarios
    │   ├── products.py       # CRUD de Productos
    │   └── orders.py         # CRUD de Pedidos y Eventos
    ├── services/             # Lógica de negocio
    │   ├── user_service.py
    │   ├── product_service.py
    │   └── order_service.py
    ├── models/               # Modelos de datos
    │   └── models.py
    └── utils/                # Utilidades
        ├── auth.py           # JWT, autenticación
        ├── response.py       # Formato de respuestas
        ├── validators.py     # Validaciones
        └── dynamodb.py       # Cliente DynamoDB
```

## 🚀 Requisitos

- Node.js 18+
- Python 3.9+
- AWS CLI configurado
- Serverless Framework

## 📦 Instalación

### 1. Clonar y preparar el proyecto

```bash
cd /home/misha/Escritorio/KFC
```

### 2. Instalar dependencias globales

```bash
npm install -g serverless
npm install
```

### 3. Configurar AWS

```bash
# Configurar credenciales AWS
aws configure

# O usar variables de entorno
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=us-east-1
```

### 4. Instalar dependencias Python (opcional para desarrollo local)

```bash
pip install -r requirements.txt
```

## 🌍 Despliegue

### Deploy a AWS (Dev)

```bash
serverless deploy --stage dev
```

### Deploy a AWS (Prod)

```bash
serverless deploy --stage prod
```

### Desplegar solo una función

```bash
serverless deploy function -f login --stage dev
```

## 🧪 Pruebas Locales

### Ejecutar con Serverless Offline

```bash
serverless offline start
```

El servidor local estará disponible en: `http://localhost:3000`

### Pruebas con cURL

#### 1. Registrar nuevo usuario

```bash
curl -X POST http://localhost:3000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "customer@kfc.com",
    "password": "SecurePass123",
    "name": "Juan Pérez",
    "phone": "987654321",
    "tenantId": "kfc-main"
  }'
```

#### 2. Login

```bash
curl -X POST http://localhost:3000/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "customer@kfc.com",
    "password": "SecurePass123",
    "tenantId": "kfc-main"
  }'
```

Respuesta:
```json
{
  "success": true,
  "message": "Login successful",
  "data": {
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "user": {
      "userId": "uuid...",
      "email": "customer@kfc.com",
      "name": "Juan Pérez",
      "role": "customer"
    }
  }
}
```

#### 3. Crear producto (admin solo)

```bash
curl -X POST http://localhost:3000/products \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {TOKEN}" \
  -d '{
    "tenantId": "kfc-main",
    "name": "Pollo Crujiente",
    "category": "main",
    "price": 35.99,
    "description": "Piezas de pollo crujiente fresho",
    "stock": 100,
    "available": true
  }'
```

#### 4. Listar productos

```bash
curl -X GET http://localhost:3000/products?tenantId=kfc-main
```

#### 5. Crear pedido

```bash
curl -X POST http://localhost:3000/orders \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {TOKEN}" \
  -d '{
    "tenantId": "kfc-main",
    "userId": "user-id",
    "items": [
      {
        "productId": "product-id",
        "quantity": 2,
        "unitPrice": 35.99,
        "name": "Pollo Crujiente"
      }
    ],
    "totalAmount": 71.98,
    "deliveryAddress": "Jr. Principal 123, Lima",
    "deliveryPhone": "987654321",
    "notes": "Sin picante"
  }'
```

#### 6. Actualizar estado del pedido

```bash
curl -X PUT http://localhost:3000/orders/{orderId}/status \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {TOKEN}" \
  -d '{
    "status": "cooking"
  }'
```

## 📊 Estructura de Datos

### Usuarios (DynamoDB)

```
PK: tenantId (String)
SK: userId (String)
GSI: emailIndex -> email (String)

Atributos:
- email: String
- name: String
- passwordHash: String
- role: String (customer, admin, cook, dispatcher, delivery)
- phone: String
- isActive: Boolean
- createdAt: ISO String
- updatedAt: ISO String
```

### Productos (DynamoDB)

```
PK: tenantId (String)
SK: productId (String)
GSI: categoryIndex -> (tenantId, category)

Atributos:
- name: String
- category: String
- price: Number
- description: String
- imageUrl: String
- available: Boolean
- stock: Number
- createdAt: ISO String
- updatedAt: ISO String
```

### Pedidos (DynamoDB)

```
PK: tenantId (String)
SK: orderId (String)
GSI: userIdIndex -> (tenantId, userId)
GSI: createdAtIndex -> (tenantId, createdAt)

Atributos:
- userId: String
- items: Array<{productId, quantity, unitPrice}>
- totalAmount: Number
- status: String (pending, accepted, cooking, ready, dispatching, delivered)
- deliveryAddress: String
- deliveryPhone: String
- notes: String
- assignedCook: String (userId)
- assignedDispatcher: String (userId)
- assignedDelivery: String (userId)
- createdAt: ISO String
- updatedAt: ISO String
```

## 🔐 Autenticación

Sistema basado en JWT con roles:

- **customer**: Cliente que realiza pedidos
- **admin**: Administrador del sistema
- **cook**: Chef que prepara la comida
- **dispatcher**: Encargado de empacar
- **delivery**: Repartidor

## 📝 Variables de Entorno

Crear archivo `.env`:

```bash
JWT_SECRET=your-secure-secret-key-change-in-production
AWS_REGION=us-east-1
```

## 🗺️ Roadmap (Próximos Pasos - 70%)

### Q1 2025
- [ ] Step Functions para workflow de pedidos
- [ ] Dashboard en tiempo real con WebSockets
- [ ] Notificaciones por SNS/SES
- [ ] Geofencing para entregas

### Q2 2025
- [ ] Frontend con React/Vue
- [ ] Mobile App
- [ ] Integración con pasarelas de pago
- [ ] Analytics y reportes

## 🐛 Troubleshooting

### Error: "Module not found"

```bash
pip install -r requirements.txt
```

### Error: "Unauthorized"

- Verificar que el token JWT es válido
- Verificar que el header es: `Authorization: Bearer {TOKEN}`

### Error: "DynamoDB table not found"

```bash
# Asegurarse de que las tablas estén creadas
serverless deploy --stage dev
```

## 📞 Soporte

Para problemas o preguntas sobre la implementación, revisar:
- [AWS Lambda Documentation](https://docs.aws.amazon.com/lambda/)
- [Serverless Framework Docs](https://www.serverless.com/framework/docs)
- [DynamoDB Guide](https://docs.aws.amazon.com/dynamodb/)

## 📄 Licencia

Proyecto educativo - KFC Order Management System 2025

---

**Última actualización**: 22 de Noviembre, 2025
**Versión**: 0.3.0 (30% Avance)
