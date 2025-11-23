# 🚀 GUÍA RÁPIDA DE DESPLIEGUE - KFC ORDER SYSTEM

## 1️⃣ PREPARACIÓN INICIAL (5 min)

### Instalar Herramientas Globales

```bash
# Instalar Node.js (si no lo tienes)
# Descargar de: https://nodejs.org/

# Instalar Serverless Framework
npm install -g serverless

# Instalar AWS CLI
# Descargar de: https://aws.amazon.com/cli/
```

### Verificar Instalación

```bash
node --version          # Debe ser v18+
npm --version
serverless --version   # Debe ser v3+
aws --version
```

---

## 2️⃣ CONFIGURAR AWS (10 min)

### Opción A: Usar AWS Console

1. Ir a: https://console.aws.amazon.com/
2. Login con tu cuenta AWS
3. Ir a IAM → Users → Create User
4. Nombre: `serverless-admin`
5. Attach Policy: `AdministratorAccess`
6. Create Access Key
7. Copiar: Access Key ID y Secret Access Key

### Opción B: Con AWS CLI

```bash
aws configure

# Ingresa:
# AWS Access Key ID: [tu-access-key]
# AWS Secret Access Key: [tu-secret-key]
# Default region name: us-east-1
# Default output format: json
```

### Verificar Configuración

```bash
aws sts get-caller-identity
# Debe retornar tu Account ID
```

---

## 3️⃣ DESCARGAR Y PREPARAR PROYECTO (5 min)

```bash
cd /home/misha/Escritorio/KFC

# Instalar dependencias Node
npm install

# Crear archivo .env
cp .env.example .env

# (Editar .env con tus valores si es necesario)
```

---

## 4️⃣ PRUEBAS LOCALES (10 min)

### Iniciar Servidor Local

```bash
npm run dev
# O manualmente:
serverless offline start
```

Espera hasta ver: `Server ready: http://localhost:3000`

### Pruebas en otra terminal

```bash
# Test 1: Registrar usuario
curl -X POST http://localhost:3000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@kfc.com",
    "password": "Test123456",
    "name": "Test User",
    "tenantId": "kfc-main"
  }'

# Respuesta esperada:
# {
#   "success": true,
#   "message": "User registered successfully",
#   "data": {
#     "token": "eyJhbGc...",
#     "user": {...}
#   }
# }
```

**Copiar el token para las siguientes pruebas**

```bash
export TOKEN="eyJhbGc..."

# Test 2: Listar productos
curl -X GET http://localhost:3000/products?tenantId=kfc-main

# Test 3: Ver tu perfil
curl -X GET http://localhost:3000/users/tu-user-id \
  -H "Authorization: Bearer $TOKEN"
```

---

## 5️⃣ DESPLEGAR A AWS (15 min)

### Desplegar a DEV

```bash
npm run deploy

# O manualmente:
serverless deploy --stage dev

# Espera 2-3 minutos...
# Verás el output con los endpoints
```

### Desplegar a PROD

```bash
npm run deploy:prod
# O:
serverless deploy --stage prod
```

### Ver Outputs

Después del deploy, verás algo como:

```
endpoints:
  POST - https://abc123.execute-api.us-east-1.amazonaws.com/dev/auth/login
  POST - https://abc123.execute-api.us-east-1.amazonaws.com/dev/auth/register
  POST - https://abc123.execute-api.us-east-1.amazonaws.com/dev/products
  GET  - https://abc123.execute-api.us-east-1.amazonaws.com/dev/products
  ...
```

---

## 6️⃣ PRUEBAS EN AWS (10 min)

```bash
export API_URL="https://abc123.execute-api.us-east-1.amazonaws.com/dev"

# Test 1: Register en AWS
curl -X POST $API_URL/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "aws@kfc.com",
    "password": "Test123456",
    "name": "AWS User",
    "tenantId": "kfc-main"
  }'

# Test 2: Login en AWS
curl -X POST $API_URL/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "aws@kfc.com",
    "password": "Test123456",
    "tenantId": "kfc-main"
  }'

# Copiar el token
export AWS_TOKEN="eyJhbGc..."

# Test 3: Listar productos
curl -X GET "$API_URL/products?tenantId=kfc-main"
```

---

## 7️⃣ MONITORAR EN AWS CONSOLE

### Ver Logs de Lambda

```bash
serverless logs -f login --stage dev
# O en consola:
# CloudWatch → Log Groups → /aws/lambda/kfc-order-system-*
```

### Ver Tablas DynamoDB

```
AWS Console → DynamoDB → Tables:
- kfc-order-system-users-dev
- kfc-order-system-products-dev
- kfc-order-system-orders-dev
- kfc-order-system-tenants-dev
```

### Ver Eventos en EventBridge

```
AWS Console → EventBridge → Event Buses:
- kfc-order-system-event-bus-dev
```

---

## 8️⃣ ESTRUCTURA DE LA RESPUESTA API

Todas las respuestas siguen este formato:

```json
{
  "success": true,
  "message": "Operation successful",
  "data": {
    "key": "value"
  }
}
```

Error:

```json
{
  "success": false,
  "error": "Error message",
  "details": "Additional details if available"
}
```

---

## 9️⃣ TABLA DE REFERENCIA RÁPIDA

| Comando | Descripción |
|---------|-------------|
| `npm run dev` | Inicia servidor local |
| `npm run deploy` | Deploy a DEV en AWS |
| `npm run deploy:prod` | Deploy a PROD en AWS |
| `npm run remove` | Elimina recursos de AWS |
| `serverless logs -f {nombre}` | Ver logs de una función |
| `aws dynamodb scan --table-name {table}` | Verificar datos en DynamoDB |

---

## 🔟 SOLUCIÓN DE PROBLEMAS

### ❌ Error: "AccessDenied" en deploy

```bash
# Verificar credenciales AWS
aws sts get-caller-identity

# Si es vacío, reintentar configure
aws configure
```

### ❌ Error: "Table already exists"

```bash
# Elimina el stack anterior
npm run remove

# Espera 1 minuto y vuelve a desplegar
npm run deploy
```

### ❌ Error: "Module not found (boto3)"

```bash
# Para desarrollo local:
pip install -r requirements.txt

# El serverless framework lo instala automáticamente en el deploy
```

### ❌ Error: "Unauthorized" en requests

```bash
# Verificar que el token no expiró
# Registro/Login nuevamente
# Incluir header correcto:
# Authorization: Bearer {TOKEN}
```

---

## ✅ CHECKLIST FINAL

- [ ] AWS CLI configurado
- [ ] Serverless Framework instalado
- [ ] Credenciales AWS válidas
- [ ] Proyecto clonado
- [ ] npm install ejecutado
- [ ] Pruebas locales pasando
- [ ] Deployado a AWS
- [ ] Pruebas en AWS funcionando
- [ ] Logs visibles en CloudWatch

---

## 📊 COSTOS ESTIMADOS (Primeros 30 días)

- Lambda: $0 - $5 (free tier: 1M requests)
- DynamoDB: $0 - $5 (pay per request)
- API Gateway: $0 - $3 (free tier: 1M API calls)
- EventBridge: $0 - $1
- **Total esperado**: Dentro del free tier (~$0)

⚠️ Nota: Los costos pueden variar según uso.

---

## 📞 CONTACTO Y AYUDA

Si tienes problemas:

1. Revisar logs: `serverless logs -f {function} --stage dev`
2. Verificar DynamoDB: AWS Console → DynamoDB
3. Revisar errores en CloudWatch
4. Revisar documentación: [docs.serverless.com](https://docs.serverless.com)

---

**Última actualización**: 22 de Noviembre, 2025
**Tiempo estimado de despliegue**: 30-40 minutos (primera vez)
