# 📋 DATOS DE PRUEBA - KFC ORDER SYSTEM

## Usuarios Predefinidos (para manual setup)

### Admin User
```json
{
  "email": "admin@kfc.com",
  "password": "Admin123456",
  "name": "Administrador KFC",
  "role": "admin",
  "tenantId": "kfc-main"
}
```

### Cook Users
```json
{
  "email": "cook1@kfc.com",
  "password": "Cook123456",
  "name": "Chef Juan García",
  "role": "cook",
  "tenantId": "kfc-main"
}

{
  "email": "cook2@kfc.com",
  "password": "Cook123456",
  "name": "Chef María López",
  "role": "cook",
  "tenantId": "kfc-main"
}
```

### Dispatcher Users
```json
{
  "email": "dispatcher1@kfc.com",
  "password": "Disp123456",
  "name": "Despachador Carlos",
  "role": "dispatcher",
  "tenantId": "kfc-main"
}
```

### Delivery Users
```json
{
  "email": "delivery1@kfc.com",
  "password": "Deliv123456",
  "name": "Repartidor Pedro",
  "role": "delivery",
  "tenantId": "kfc-main"
}

{
  "email": "delivery2@kfc.com",
  "password": "Deliv123456",
  "name": "Repartidor Roberto",
  "role": "delivery",
  "tenantId": "kfc-main"
}
```

### Customer Users
```json
{
  "email": "customer1@kfc.com",
  "password": "Cust123456",
  "name": "Juan Pérez Cliente",
  "role": "customer",
  "tenantId": "kfc-main"
}

{
  "email": "customer2@kfc.com",
  "password": "Cust123456",
  "name": "María Rodríguez",
  "role": "customer",
  "tenantId": "kfc-main"
}
```

---

## Productos KFC (Catálogo Básico)

### Categoría: Main (Platos Principales)

```json
{
  "name": "Pollo Crujiente Individual",
  "category": "main",
  "price": 24.99,
  "description": "Piezas de pollo crujiente y jugoso",
  "stock": 150,
  "available": true,
  "tenantId": "kfc-main"
}

{
  "name": "Cubo de Pollo Familiar",
  "category": "main",
  "price": 69.99,
  "description": "8 piezas de pollo crujiente perfecto para toda la familia",
  "stock": 50,
  "available": true,
  "tenantId": "kfc-main"
}

{
  "name": "Hamburguesa KFC Doble",
  "category": "main",
  "price": 34.99,
  "description": "Doble pechuga de pollo crujiente con queso y vegetales",
  "stock": 100,
  "available": true,
  "tenantId": "kfc-main"
}
```

### Categoría: Sides (Acompañamientos)

```json
{
  "name": "Papas Medianas",
  "category": "sides",
  "price": 9.99,
  "description": "Papas crujientes de tamaño mediano",
  "stock": 200,
  "available": true,
  "tenantId": "kfc-main"
}

{
  "name": "Papas Grandes",
  "category": "sides",
  "price": 14.99,
  "description": "Papas crujientes de tamaño grande",
  "stock": 150,
  "available": true,
  "tenantId": "kfc-main"
}

{
  "name": "Coleslaw",
  "category": "sides",
  "price": 8.99,
  "description": "Ensalada de col fresca con salsa KFC",
  "stock": 100,
  "available": true,
  "tenantId": "kfc-main"
}

{
  "name": "Maíz con Queso",
  "category": "sides",
  "price": 11.99,
  "description": "Maíz cremoso con queso fundido",
  "stock": 80,
  "available": true,
  "tenantId": "kfc-main"
}
```

### Categoría: Bebidas

```json
{
  "name": "Gaseosa Mediana",
  "category": "beverages",
  "price": 6.99,
  "description": "Bebidas variadas (Coca-Cola, Sprite, etc)",
  "stock": 300,
  "available": true,
  "tenantId": "kfc-main"
}

{
  "name": "Gaseosa Grande",
  "category": "beverages",
  "price": 9.99,
  "description": "Bebidas variadas tamaño grande",
  "stock": 250,
  "available": true,
  "tenantId": "kfc-main"
}

{
  "name": "Jugo Natural",
  "category": "beverages",
  "price": 7.99,
  "description": "Jugo natural de naranja o piña",
  "stock": 100,
  "available": true,
  "tenantId": "kfc-main"
}

{
  "name": "Cerveza Artesanal",
  "category": "beverages",
  "price": 12.99,
  "description": "Selección de cervezas artesanales",
  "stock": 80,
  "available": true,
  "tenantId": "kfc-main"
}
```

### Categoría: Combos

```json
{
  "name": "Combo Individual",
  "category": "combos",
  "price": 39.99,
  "description": "Pollo + Papas + Bebida + Postre",
  "stock": 100,
  "available": true,
  "tenantId": "kfc-main"
}

{
  "name": "Combo Familiar",
  "category": "combos",
  "price": 89.99,
  "description": "Cubo de 8 piezas + 2 Papas grandes + 2 Bebidas",
  "stock": 50,
  "available": true,
  "tenantId": "kfc-main"
}
```

---

## Ejemplos de Pedidos (JSON)

### Pedido Simple - Cliente 1

```json
{
  "tenantId": "kfc-main",
  "items": [
    {
      "productId": "product-001",
      "quantity": 2,
      "unitPrice": 24.99,
      "name": "Pollo Crujiente Individual"
    },
    {
      "productId": "product-005",
      "quantity": 1,
      "unitPrice": 14.99,
      "name": "Papas Grandes"
    },
    {
      "productId": "product-008",
      "quantity": 2,
      "unitPrice": 9.99,
      "name": "Gaseosa Mediana"
    }
  ],
  "totalAmount": 94.95,
  "deliveryAddress": "Jr. Principal 123, Lima 15001",
  "deliveryPhone": "+51987654321",
  "notes": "Sin picante, entregar en la puerta principal"
}
```

### Pedido Familiar - Cliente 2

```json
{
  "tenantId": "kfc-main",
  "items": [
    {
      "productId": "product-002",
      "quantity": 1,
      "unitPrice": 69.99,
      "name": "Cubo de Pollo Familiar"
    },
    {
      "productId": "product-006",
      "quantity": 2,
      "unitPrice": 14.99,
      "name": "Papas Grandes"
    },
    {
      "productId": "product-009",
      "quantity": 2,
      "unitPrice": 9.99,
      "name": "Gaseosa Grande"
    },
    {
      "productId": "product-007",
      "quantity": 1,
      "unitPrice": 8.99,
      "name": "Coleslaw"
    }
  ],
  "totalAmount": 148.93,
  "deliveryAddress": "Av. Paseo de la República 450, Lima 15046",
  "deliveryPhone": "+51987654322",
  "notes": "Llegamos en 15 minutos, esperar en la puerta"
}
```

---

## Tenants (Multi-Tenancy)

### KFC Main Tenant

```json
{
  "tenantId": "kfc-main",
  "name": "KFC Perú",
  "description": "Kentucky Fried Chicken - Perú",
  "country": "PE",
  "timezone": "America/Lima",
  "currency": "PEN",
  "status": "active"
}
```

### Future Tenants (Para expandir a otros restaurantes)

```json
{
  "tenantId": "pizza-hut-main",
  "name": "Pizza Hut Perú",
  "country": "PE",
  "status": "active"
}

{
  "tenantId": "bembos-main",
  "name": "Bembos Perú",
  "country": "PE",
  "status": "active"
}
```

---

## Órdenes de Estado (Status Transitions)

### Actualizar a Cooking (Chef)

```bash
curl -X PUT {API_URL}/orders/{orderId}/status \
  -H "Authorization: Bearer {COOK_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "cooking"
  }'

# Respuesta:
{
  "success": true,
  "data": {
    "orderId": "order-001",
    "status": "cooking",
    "assignedCook": "cook-001",
    "updatedAt": "2025-11-22T10:30:00"
  }
}
```

### Actualizar a Ready (Chef)

```bash
curl -X PUT {API_URL}/orders/{orderId}/status \
  -H "Authorization: Bearer {COOK_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "ready"
  }'
```

### Actualizar a Dispatching (Dispatcher)

```bash
curl -X PUT {API_URL}/orders/{orderId}/status \
  -H "Authorization: Bearer {DISPATCHER_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "dispatching"
  }'
```

### Actualizar a Delivered (Driver)

```bash
curl -X PUT {API_URL}/orders/{orderId}/status \
  -H "Authorization: Bearer {DELIVERY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "delivered"
  }'
```

---

## Flujo de Prueba Completo (Paso a Paso)

### 1. Registrar Cliente

```bash
curl -X POST http://localhost:3000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "cliente1@kfc.com",
    "password": "Cliente123",
    "name": "Juan Pérez",
    "tenantId": "kfc-main"
  }'

# Guardar: token y userId
```

### 2. Registrar Chef

```bash
curl -X POST http://localhost:3000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "chef1@kfc.com",
    "password": "Chef123",
    "name": "Chef Carlos",
    "role": "cook",
    "tenantId": "kfc-main"
  }'
```

### 3. Listar Productos

```bash
curl -X GET "http://localhost:3000/products?tenantId=kfc-main"
# Guardar: productId del pollo
```

### 4. Crear Pedido

```bash
curl -X POST http://localhost:3000/orders \
  -H "Authorization: Bearer {CLIENTE_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "tenantId": "kfc-main",
    "items": [...],
    "totalAmount": 94.95,
    "deliveryAddress": "Jr. Principal 123",
    "deliveryPhone": "+51987654321"
  }'

# Guardar: orderId
```

### 5. Ver Pedido

```bash
curl -X GET http://localhost:3000/orders/{orderId} \
  -H "Authorization: Bearer {CLIENTE_TOKEN}"
```

### 6. Chef Acepta y Comienza Cocina

```bash
curl -X PUT http://localhost:3000/orders/{orderId}/status \
  -H "Authorization: Bearer {CHEF_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"status": "cooking"}'
```

### 7. Chef Marca como Listo

```bash
curl -X PUT http://localhost:3000/orders/{orderId}/status \
  -H "Authorization: Bearer {CHEF_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"status": "ready"}'
```

### 8. Cliente ve pedido listo

```bash
curl -X GET http://localhost:3000/orders/{orderId} \
  -H "Authorization: Bearer {CLIENTE_TOKEN}"

# status: "ready"
```

---

## Monitoreo de Eventos

### Listar Eventos en EventBridge

```bash
aws events list-rules --event-bus-name kfc-order-system-event-bus-dev

aws events list-targets-by-rule \
  --rule "kfc-order-system-event-bus-dev" \
  --event-bus-name kfc-order-system-event-bus-dev
```

### Ver Logs en CloudWatch

```bash
# Ver logs de Lambda
serverless logs -f createOrder --stage dev

# Ver logs de un pedido específico
aws logs filter-log-events \
  --log-group-name "/aws/lambda/kfc-order-system-createOrder-dev" \
  --filter-pattern "order-001"
```

---

**Última actualización**: 22 de Noviembre, 2025
