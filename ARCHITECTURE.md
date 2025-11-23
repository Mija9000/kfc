# 📐 KFC Order Management System - Diagrama de Arquitectura

## Arquitectura General

```
┌─────────────────────────────────────────────────────────────────┐
│                     CLIENTES                                     │
│              (Web + Mobile - Future)                             │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                   API GATEWAY (REST)                             │
│        (Punto de entrada único para todas las APIs)              │
└────┬─────────┬──────────┬──────────┬──────────┬─────────┬────────┘
     │         │          │          │          │         │
     ▼         ▼          ▼          ▼          ▼         ▼
  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐
  │Login │ │Users │ │Prods │ │Orders│ │Status│ │Events│
  │Lambda│ │Lambda│ │Lambda│ │Lambda│ │Lambda│ │Lambda│
  └───┬──┘ └───┬──┘ └───┬──┘ └───┬──┘ └───┬──┘ └───┬──┘
      │        │        │        │        │         │
      └────────┴────────┴────────┴────────┴─────────┘
               │
               ▼
┌─────────────────────────────────────────────────────────────────┐
│                    DYNAMODB TABLES                               │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐            │
│  │  Users       │ │  Products    │ │  Orders      │            │
│  │  (Multi-t)   │ │  (Multi-t)   │ │  (Multi-t)   │            │
│  └──────────────┘ └──────────────┘ └──────────────┘            │
│  ┌──────────────┐                                               │
│  │  Tenants     │                                               │
│  └──────────────┘                                               │
└─────────────────────────────────────────────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────────────────────────┐
│                    EVENTBRIDGE                                   │
│         (Sistema de eventos - EDA - Event Driven Arch)          │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Topics:                                                 │  │
│  │  - Order Created                                         │  │
│  │  - Order Status Changed                                  │  │
│  │  - Order Completed                                       │  │
│  └──────────────────────────────────────────────────────────┘  │
└────┬──────────────────────────────────────────────────────┬────┘
     │                                                       │
     ▼                                                       ▼
┌──────────────────────────┐          ┌────────────────────────┐
│  STEP FUNCTIONS          │          │  SNS Notifications    │
│  (Workflow Orquestación) │          │  (Future)              │
│                          │          └────────────────────────┘
│ 1. Order Received        │
│ 2. Cook Assignment       │
│ 3. Cooking Process       │
│ 4. Ready for Dispatch    │
│ 5. Dispatcher Assignment │
│ 6. Delivery Assignment   │
│ 7. Delivery Complete     │
└────────┬─────────────────┘
         │
         ▼
    ┌─────────┐
    │   S3    │
    │ (Logs)  │
    └─────────┘
```

## Flujo de Autenticación (JWT)

```
┌─────────────────────────────────────────────────┐
│ Cliente envía credenciales                       │
│ POST /auth/login                                │
│ {email, password, tenantId}                    │
└────────────────┬────────────────────────────────┘
                 ▼
┌─────────────────────────────────────────────────┐
│ Lambda: auth.login                              │
│ 1. Valida credenciales                         │
│ 2. Busca usuario en DynamoDB                   │
│ 3. Verifica contraseña (hash)                  │
└────────────────┬────────────────────────────────┘
                 ▼
┌─────────────────────────────────────────────────┐
│ Genera JWT Token                                │
│ Header: {alg: HS256, typ: JWT}                 │
│ Payload: {userId, tenantId, role, exp, iat}   │
│ Sign: HMAC SHA256                              │
└────────────────┬────────────────────────────────┘
                 ▼
┌─────────────────────────────────────────────────┐
│ Retorna Token al Cliente                        │
│ {success: true, data: {token, user}}           │
└─────────────────────────────────────────────────┘

Cliente usa token en cada request:
Header: Authorization: Bearer {TOKEN}
```

## Multi-Tenancy Architecture

```
┌────────────────────────────────────────────────────────┐
│              Tenant: KFC Main (kfc-main)              │
├────────────────────────────────────────────────────────┤
│                                                        │
│  DynamoDB Partition:                                  │
│  ┌──────────────────────────────────────────────────┐ │
│  │ PK: tenantId = "kfc-main"                        │ │
│  │ SK: userId/productId/orderId                     │ │
│  │                                                  │ │
│  │ Usuarios:                                        │ │
│  │ - admin@kfc.com                                 │ │
│  │ - cook1@kfc.com                                 │ │
│  │ - customer1@kfc.com                             │ │
│  │                                                  │ │
│  │ Productos:                                       │ │
│  │ - Pollo Crujiente                               │ │
│  │ - Hamburguesa KFC                               │ │
│  │                                                  │ │
│  │ Pedidos:                                         │ │
│  │ - Order#001                                      │ │
│  │ - Order#002                                      │ │
│  └──────────────────────────────────────────────────┘ │
│                                                        │
└────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────┐
│          Tenant: Pizza Hut (pizza-hut-main)           │
├────────────────────────────────────────────────────────┤
│                                                        │
│  DynamoDB Partition (Aislada):                        │
│  ┌──────────────────────────────────────────────────┐ │
│  │ PK: tenantId = "pizza-hut-main"                 │ │
│  │ SK: userId/productId/orderId                     │ │
│  │                                                  │ │
│  │ (Datos completamente separados de KFC)          │ │
│  └──────────────────────────────────────────────────┘ │
│                                                        │
└────────────────────────────────────────────────────────┘
```

## Flujo de Creación de Pedido (30%)

```
Cliente              API Gateway      Lambda          DynamoDB    EventBridge
   │                      │            │                 │            │
   │─POST /orders────────►│            │                 │            │
   │    {items, total}    │            │                 │            │
   │                      │            │                 │            │
   │                      │──create_order────►│          │            │
   │                      │                   │          │            │
   │                      │                   ├─PUT Item─►│            │
   │                      │                   │           │            │
   │                      │                   │◄──Item OK──┤            │
   │                      │                   │           │            │
   │                      │                   ├─PutEvent──────────────►│
   │                      │                   │           │   Order    │
   │                      │                   │           │  Created   │
   │                      │                   │           │   Event    │
   │                      │                   │           │            │
   │                      │◄───orderId────────┤           │            │
   │◄────Order Created────┤                   │           │            │
   │   {orderId, status}  │                   │           │            │
   │                      │                   │           │            │
   
   Siguiente en workflow (70%):
   EventBridge ──► Step Functions ──► Assign Cook ──► DynamoDB
```

## Roles y Permisos (RBAC)

```
┌──────────────────────────────────────────────────────┐
│ CUSTOMER (Cliente)                                   │
├──────────────────────────────────────────────────────┤
│ ✓ Ver su perfil                                      │
│ ✓ Ver catálogo de productos                         │
│ ✓ Crear pedidos                                     │
│ ✓ Ver sus propios pedidos                           │
│ ✓ Ver estado de sus pedidos                         │
│ ✗ Ver pedidos de otros                              │
│ ✗ Modificar estado de pedidos                       │
└──────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────┐
│ COOK (Chef)                                          │
├──────────────────────────────────────────────────────┤
│ ✓ Ver pedidos asignados                             │
│ ✓ Ver todos los pedidos en "cooking"                │
│ ✓ Actualizar estado a "ready"                       │
│ ✓ Ver productos                                     │
│ ✗ Modificar productos                               │
│ ✗ Ver información del cliente                       │
└──────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────┐
│ DISPATCHER (Despachador)                             │
├──────────────────────────────────────────────────────┤
│ ✓ Ver pedidos listos                                │
│ ✓ Actualizar estado a "dispatching"                 │
│ ✓ Asignar repartidor                                │
│ ✗ Modificar detalles de pedidos                     │
│ ✗ Cancelar pedidos                                  │
└──────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────┐
│ DELIVERY (Repartidor)                                │
├──────────────────────────────────────────────────────┤
│ ✓ Ver pedidos para entrega                          │
│ ✓ Actualizar ubicación (Future)                     │
│ ✓ Marcar como entregado                             │
│ ✓ Ver dirección del cliente                         │
│ ✗ Modificar detalles de pedidos                     │
└──────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────┐
│ ADMIN (Administrador)                                │
├──────────────────────────────────────────────────────┤
│ ✓ Acceso completo a todos los recursos              │
│ ✓ Crear/modificar/eliminar productos                │
│ ✓ Crear/modificar/eliminar usuarios                 │
│ ✓ Ver todos los pedidos                             │
│ ✓ Estadísticas y reportes (Future)                  │
│ ✓ Configurar sistema                                │
└──────────────────────────────────────────────────────┘
```

## Estados de Pedido (Workflow)

```
                    ┌─────────────┐
                    │   PENDING   │ ◄─── Cliente crea pedido
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │  ACCEPTED   │ ◄─── Admin acepta
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │  COOKING    │ ◄─── Cook comienza
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │    READY    │ ◄─── Cook termina
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │ DISPATCHING │ ◄─── Dispatcher empaca
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │ DELIVERING  │ ◄─── Driver en ruta
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │ DELIVERED   │ ◄─── Completado
                    └─────────────┘
                    
Casos especiales:
PENDING ──► CANCELLED (Cliente cancela)
READY   ──► CANCELLED (Admin cancela)
```

## Endpoints del 30% (Actual)

```
AUTENTICACIÓN
POST   /auth/login              - Login de usuario
POST   /auth/register           - Registrar nuevo usuario

USUARIOS
POST   /users                   - Crear usuario (admin)
GET    /users                   - Listar usuarios (admin)
GET    /users/{userId}          - Obtener usuario
PUT    /users/{userId}          - Actualizar usuario

PRODUCTOS
POST   /products                - Crear producto (admin)
GET    /products                - Listar productos
GET    /products/{productId}    - Obtener producto
PUT    /products/{productId}    - Actualizar producto (admin)
DELETE /products/{productId}    - Eliminar producto (admin)

PEDIDOS
POST   /orders                  - Crear pedido
GET    /orders                  - Listar pedidos
GET    /orders/{orderId}        - Obtener pedido
PUT    /orders/{orderId}/status - Actualizar estado

EVENTOS (Internal)
EventBridge: Order Created
EventBridge: Order Status Changed
```

## Próximas Etapas (70% Restante)

### Dashboard Real-Time (20%)
- WebSockets para actualizaciones en vivo
- Métricas en tiempo real
- Notificaciones push

### Step Functions Workflow (20%)
- Orquestación completa de estados
- Asignación automática de personal
- Escalado automático

### Geofencing & Delivery (15%)
- Integración con Google Maps
- Rastreo de repartidor
- Geofencing automático

### Pagos & Notificaciones (15%)
- Integración con pasarelas de pago
- SNS/SES para notificaciones
- Facturación automática

---

**Diagrama generado**: 22 de Noviembre, 2025
