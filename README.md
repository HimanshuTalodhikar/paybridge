# PayBridge - Payment Gateway Simulation

PayBridge is a microservices-based full-stack project simulating a payment gateway (like Razorpay). Businesses can register as merchants, get API keys, and simulate payments using an event-driven architecture.

## Architecture Explanation

The system is designed using event-driven microservices:

- **Merchant Service**: Manages business registrations and API key generation.
- **Order Service**: Creates payment orders after validating the merchant's API key. Publishes `ORDER_CREATED` event to Kafka.
- **Transaction Service**: Consumes order and payment events, tracking the lifecycle of a transaction in the database.
- **Payment Service**: Simulates the actual payment process (UPI, CARD, NETBANKING) and randomly marks it SUCCESS or FAILED. Publishes `PAYMENT_SUCCESS` or `PAYMENT_FAILED` events.
- **Wallet Service**: Consumes payment events to maintain the merchant's balance.
- **Settlement Service**: Processes settlements from the wallet to the merchant's bank account.
- **Webhook Service**: Consumes payment events and delivers webhooks to the merchant's registered `callbackUrl`.
- **API Gateway**: Spring Cloud Gateway to route frontend requests to appropriate microservices.

**Communication**:
- Synchronous (REST): Frontend -> API Gateway -> Services. Order -> Merchant (Validation).
- Asynchronous (Kafka): Order -> Transaction, Payment -> Transaction/Wallet/Webhook.

## Folder Structure

```
paybridge/
├── api-gateway/            # Routes traffic to microservices (Port 8080)
├── merchant-service/       # Merchant and API key mgmt (Port 8081)
├── order-service/          # Order creation (Port 8082)
├── transaction-service/    # Transaction tracking (Port 8083)
├── payment-service/        # Payment simulation (Port 8084)
├── wallet-service/         # Merchant wallet (Port 8085)
├── settlement-service/     # Settlement logic (Port 8086)
├── webhook-service/        # Webhook delivery (Port 8087)
├── frontend/               # React + Tailwind Frontend (Port 5173)
├── docker-compose.yml      # Infra: Postgres, Kafka, Zookeeper, Redis
└── init-dbs.sql            # Script to initialize databases
```

## Setup & Run Instructions

### 1. Start Infrastructure
Run the Docker Compose file to start PostgreSQL, Kafka, and Redis:
```bash
docker-compose up -d
```

### 2. Start Backend Microservices
In separate terminal tabs, navigate to each service directory and run:
```bash
cd merchant-service && ./mvnw spring-boot:run
cd order-service && ./mvnw spring-boot:run
cd transaction-service && ./mvnw spring-boot:run
cd payment-service && ./mvnw spring-boot:run
cd wallet-service && ./mvnw spring-boot:run
cd api-gateway && ./mvnw spring-boot:run
```
*(Ensure you start the API Gateway last so it can route to active services)*

### 3. Start Frontend
```bash
cd frontend
npm run dev
```
Open `http://localhost:5173` in your browser.

## Sample API Requests (Postman/cURL)

### 1. Register Merchant
```bash
curl -X POST http://localhost:8080/api/merchants/register \
-H "Content-Type: application/json" \
-d '{
    "businessName": "Zomato",
    "email": "payments@zomato.com",
    "password": "secure123",
    "callbackUrl": "https://webhook.site/test"
}'
```

### 2. Create Order
Replace `pk_test_...` with the generated API key.
```bash
curl -X POST http://localhost:8080/api/orders/create \
-H "X-API-KEY: pk_test_YOUR_KEY_HERE" \
-H "Content-Type: application/json" \
-d '{
    "amount": 50000,
    "currency": "INR",
    "receipt": "receipt_101"
}'
```

### 3. Simulate Payment
Replace `order_id_here` with the ID received from Create Order.
```bash
curl -X POST http://localhost:8080/api/payments/pay \
-H "Content-Type: application/json" \
-d '{
    "orderId": "order_id_here",
    "paymentMethod": "UPI"
}'
```
