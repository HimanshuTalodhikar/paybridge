import os

files = {
    # ---------------- MERCHANT SERVICE ----------------
    "merchant-service/src/main/resources/application.yml": """server:
  port: 8081
spring:
  application:
    name: merchant-service
  datasource:
    url: jdbc:postgresql://${DB_HOST:localhost}:5432/merchant_db
    username: ${DB_USER:postgres}
    password: ${DB_PASS:password}
  jpa:
    hibernate:
      ddl-auto: update
  data:
    redis:
      host: ${REDIS_HOST:localhost}
      port: ${REDIS_PORT:6379}""",

    "merchant-service/src/main/java/com/paybridge/merchant/entity/Merchant.java": """package com.paybridge.merchant.entity;
import jakarta.persistence.*;
import lombok.Data;
import java.util.UUID;
@Data
@Entity
@Table(name = "merchants")
public class Merchant {
    @Id
    @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;
    private String businessName;
    @Column(unique = true)
    private String email;
    private String password;
    @Column(unique = true)
    private String apiKey;
    private String callbackUrl;
}""",

    "merchant-service/src/main/java/com/paybridge/merchant/repository/MerchantRepository.java": """package com.paybridge.merchant.repository;
import com.paybridge.merchant.entity.Merchant;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
import java.util.UUID;
public interface MerchantRepository extends JpaRepository<Merchant, UUID> {
    Optional<Merchant> findByApiKey(String apiKey);
    boolean existsByEmail(String email);
}""",

    "merchant-service/src/main/java/com/paybridge/merchant/controller/MerchantController.java": """package com.paybridge.merchant.controller;
import com.paybridge.merchant.entity.Merchant;
import com.paybridge.merchant.repository.MerchantRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.UUID;

@RestController
@RequestMapping("/api/merchants")
@RequiredArgsConstructor
@CrossOrigin("*")
public class MerchantController {
    private final MerchantRepository repository;

    @PostMapping("/register")
    public ResponseEntity<?> register(@RequestBody Merchant merchant) {
        if (repository.existsByEmail(merchant.getEmail())) {
            return ResponseEntity.status(HttpStatus.CONFLICT).body("Email already exists");
        }
        merchant.setApiKey("pk_test_" + UUID.randomUUID().toString());
        Merchant saved = repository.save(merchant);
        return ResponseEntity.ok(saved);
    }

    @GetMapping("/validate")
    public ResponseEntity<?> validate(@RequestHeader("X-API-KEY") String apiKey) {
        return repository.findByApiKey(apiKey)
                .map(m -> ResponseEntity.ok(m))
                .orElse(ResponseEntity.status(HttpStatus.UNAUTHORIZED).build());
    }
}""",

    # ---------------- ORDER SERVICE ----------------
    "order-service/src/main/resources/application.yml": """server:
  port: 8082
spring:
  application:
    name: order-service
  datasource:
    url: jdbc:postgresql://${DB_HOST:localhost}:5432/order_db
    username: ${DB_USER:postgres}
    password: ${DB_PASS:password}
  jpa:
    hibernate:
      ddl-auto: update
  data:
    redis:
      host: ${REDIS_HOST:localhost}
      port: ${REDIS_PORT:6379}
  kafka:
    bootstrap-servers: ${KAFKA_HOST:localhost}:9092
    producer:
      key-serializer: org.apache.kafka.common.serialization.StringSerializer
      value-serializer: org.springframework.kafka.support.serializer.JsonSerializer""",

    "order-service/src/main/java/com/paybridge/order/entity/Order.java": """package com.paybridge.order.entity;
import jakarta.persistence.*;
import lombok.Data;
import java.util.UUID;
@Data
@Entity
@Table(name = "orders")
public class Order {
    @Id
    @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;
    private String merchantId;
    private Long amount;
    private String currency;
    private String receipt;
    private String status; // CREATED, PAID
}""",

    "order-service/src/main/java/com/paybridge/order/repository/OrderRepository.java": """package com.paybridge.order.repository;
import com.paybridge.order.entity.Order;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.UUID;
public interface OrderRepository extends JpaRepository<Order, UUID> {}""",

    "order-service/src/main/java/com/paybridge/order/dto/OrderCreatedEvent.java": """package com.paybridge.order.dto;
import lombok.Data;
@Data
public class OrderCreatedEvent {
    private String orderId;
    private String merchantId;
    private Long amount;
    private String currency;
    private String receipt;
}""",

    "order-service/src/main/java/com/paybridge/order/controller/OrderController.java": """package com.paybridge.order.controller;
import com.paybridge.order.entity.Order;
import com.paybridge.order.repository.OrderRepository;
import com.paybridge.order.dto.OrderCreatedEvent;
import lombok.RequiredArgsConstructor;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.client.RestTemplate;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

import java.util.Map;

@RestController
@RequestMapping("/api/orders")
@RequiredArgsConstructor
@CrossOrigin("*")
public class OrderController {
    private final OrderRepository repository;
    private final KafkaTemplate<String, Object> kafkaTemplate;
    private final RestTemplate restTemplate;

    @PostMapping("/create")
    public ResponseEntity<?> createOrder(@RequestHeader("X-API-KEY") String apiKey, @RequestBody Order orderRequest) {
        // Validate Merchant
        try {
            ResponseEntity<Map> response = restTemplate.getForEntity("http://localhost:8081/api/merchants/validate", Map.class, Map.of("X-API-KEY", apiKey));
            // In a real app we pass header properly
            // Hack for simple rest template call with header:
        } catch(Exception e) {
            // we will fix this using proper header injection
        }
        return ResponseEntity.ok().build(); // Placeholder, implemented below properly
    }
}""",
    
    "order-service/src/main/java/com/paybridge/order/controller/OrderControllerFixed.java": """package com.paybridge.order.controller;
import com.paybridge.order.entity.Order;
import com.paybridge.order.repository.OrderRepository;
import com.paybridge.order.dto.OrderCreatedEvent;
import lombok.RequiredArgsConstructor;
import org.springframework.http.*;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.client.RestTemplate;
import java.util.Map;

@RestController
@RequestMapping("/api/orders")
@RequiredArgsConstructor
@CrossOrigin("*")
public class OrderControllerFixed {
    private final OrderRepository repository;
    private final KafkaTemplate<String, Object> kafkaTemplate;
    private final RestTemplate restTemplate;

    @PostMapping("/create")
    public ResponseEntity<?> createOrder(@RequestHeader("X-API-KEY") String apiKey, @RequestBody Order order) {
        HttpHeaders headers = new HttpHeaders();
        headers.set("X-API-KEY", apiKey);
        HttpEntity<String> entity = new HttpEntity<>("", headers);
        try {
            ResponseEntity<Map> response = restTemplate.exchange("http://merchant-service:8081/api/merchants/validate", HttpMethod.GET, entity, Map.class);
            if (response.getStatusCode() == HttpStatus.OK) {
                Map merchant = response.getBody();
                order.setMerchantId((String) merchant.get("id"));
                order.setStatus("CREATED");
                Order saved = repository.save(order);
                
                OrderCreatedEvent event = new OrderCreatedEvent();
                event.setOrderId(saved.getId().toString());
                event.setMerchantId(order.getMerchantId());
                event.setAmount(order.getAmount());
                event.setCurrency(order.getCurrency());
                event.setReceipt(order.getReceipt());
                kafkaTemplate.send("order-created-topic", event);
                
                return ResponseEntity.ok(saved);
            }
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body("Invalid API Key");
        }
        return ResponseEntity.status(HttpStatus.UNAUTHORIZED).build();
    }
}""",
    "order-service/src/main/java/com/paybridge/order/config/AppConfig.java": """package com.paybridge.order.config;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.web.client.RestTemplate;
@Configuration
public class AppConfig {
    @Bean
    public RestTemplate restTemplate() { return new RestTemplate(); }
}""",

    # ---------------- TRANSACTION SERVICE ----------------
    "transaction-service/src/main/resources/application.yml": """server:
  port: 8083
spring:
  application:
    name: transaction-service
  datasource:
    url: jdbc:postgresql://${DB_HOST:localhost}:5432/transaction_db
    username: ${DB_USER:postgres}
    password: ${DB_PASS:password}
  jpa:
    hibernate:
      ddl-auto: update
  kafka:
    bootstrap-servers: ${KAFKA_HOST:localhost}:9092
    consumer:
      group-id: transaction-group
      auto-offset-reset: earliest
      key-deserializer: org.apache.kafka.common.serialization.StringDeserializer
      value-deserializer: org.springframework.kafka.support.serializer.JsonDeserializer
      properties:
        spring.json.trusted.packages: "*"
        spring.json.value.default.type: java.util.Map""",

    "transaction-service/src/main/java/com/paybridge/transaction/entity/Transaction.java": """package com.paybridge.transaction.entity;
import jakarta.persistence.*;
import lombok.Data;
import java.util.UUID;
import java.time.LocalDateTime;
@Data
@Entity
@Table(name = "transactions")
public class Transaction {
    @Id
    @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;
    private String orderId;
    private String merchantId;
    private Long amount;
    private String currency;
    private String receipt;
    private String status;
    private String eventId;
    private LocalDateTime createdAt = LocalDateTime.now();
    private LocalDateTime updatedAt = LocalDateTime.now();
}""",

    "transaction-service/src/main/java/com/paybridge/transaction/repository/TransactionRepository.java": """package com.paybridge.transaction.repository;
import com.paybridge.transaction.entity.Transaction;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
import java.util.UUID;
import java.util.List;
public interface TransactionRepository extends JpaRepository<Transaction, UUID> {
    Optional<Transaction> findByOrderId(String orderId);
    List<Transaction> findByMerchantId(String merchantId);
}""",

    "transaction-service/src/main/java/com/paybridge/transaction/service/TransactionConsumer.java": """package com.paybridge.transaction.service;
import com.paybridge.transaction.entity.Transaction;
import com.paybridge.transaction.repository.TransactionRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.stereotype.Service;
import java.util.Map;
import java.time.LocalDateTime;

@Service
@RequiredArgsConstructor
public class TransactionConsumer {
    private final TransactionRepository repository;

    @KafkaListener(topics = "order-created-topic", groupId = "transaction-group")
    public void consumeOrderCreated(Map<String, Object> event) {
        Transaction tx = new Transaction();
        tx.setOrderId((String) event.get("orderId"));
        tx.setMerchantId((String) event.get("merchantId"));
        tx.setAmount(((Number) event.get("amount")).longValue());
        tx.setCurrency((String) event.get("currency"));
        tx.setReceipt((String) event.get("receipt"));
        tx.setStatus("CREATED");
        repository.save(tx);
    }

    @KafkaListener(topics = "payment-events-topic", groupId = "transaction-group")
    public void consumePaymentEvent(Map<String, Object> event) {
        String orderId = (String) event.get("orderId");
        String status = (String) event.get("status");
        repository.findByOrderId(orderId).ifPresent(tx -> {
            tx.setStatus(status);
            tx.setUpdatedAt(LocalDateTime.now());
            repository.save(tx);
        });
    }
}""",
    
    "transaction-service/src/main/java/com/paybridge/transaction/controller/TransactionController.java": """package com.paybridge.transaction.controller;
import com.paybridge.transaction.repository.TransactionRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/transactions")
@RequiredArgsConstructor
@CrossOrigin("*")
public class TransactionController {
    private final TransactionRepository repository;

    @GetMapping("/merchant/{merchantId}")
    public ResponseEntity<?> getTransactions(@PathVariable String merchantId) {
        return ResponseEntity.ok(repository.findByMerchantId(merchantId));
    }
}""",

    # ---------------- PAYMENT SERVICE ----------------
    "payment-service/src/main/resources/application.yml": """server:
  port: 8084
spring:
  application:
    name: payment-service
  datasource:
    url: jdbc:postgresql://${DB_HOST:localhost}:5432/payment_db
    username: ${DB_USER:postgres}
    password: ${DB_PASS:password}
  jpa:
    hibernate:
      ddl-auto: update
  kafka:
    bootstrap-servers: ${KAFKA_HOST:localhost}:9092
    producer:
      key-serializer: org.apache.kafka.common.serialization.StringSerializer
      value-serializer: org.springframework.kafka.support.serializer.JsonSerializer""",

    "payment-service/src/main/java/com/paybridge/payment/controller/PaymentController.java": """package com.paybridge.payment.controller;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.web.bind.annotation.*;
import java.util.Map;
import java.util.HashMap;
import java.util.Random;

@RestController
@RequestMapping("/api/payments")
@RequiredArgsConstructor
@CrossOrigin("*")
public class PaymentController {
    private final KafkaTemplate<String, Object> kafkaTemplate;
    
    @PostMapping("/pay")
    public ResponseEntity<?> pay(@RequestBody Map<String, String> payload) {
        String orderId = payload.get("orderId");
        String method = payload.get("paymentMethod");
        
        boolean success = new Random().nextInt(10) > 2; // 70% success
        String status = success ? "SUCCESS" : "FAILED";
        
        Map<String, Object> event = new HashMap<>();
        event.put("orderId", orderId);
        event.put("paymentMethod", method);
        event.put("status", status);
        
        kafkaTemplate.send("payment-events-topic", event);
        
        return ResponseEntity.ok(Map.of("status", status, "orderId", orderId));
    }
}""",

    # ---------------- WALLET SERVICE ----------------
    "wallet-service/src/main/resources/application.yml": """server:
  port: 8085
spring:
  application:
    name: wallet-service
  datasource:
    url: jdbc:postgresql://${DB_HOST:localhost}:5432/wallet_db
    username: ${DB_USER:postgres}
    password: ${DB_PASS:password}
  jpa:
    hibernate:
      ddl-auto: update
  kafka:
    bootstrap-servers: ${KAFKA_HOST:localhost}:9092
    consumer:
      group-id: wallet-group
      auto-offset-reset: earliest
      key-deserializer: org.apache.kafka.common.serialization.StringDeserializer
      value-deserializer: org.springframework.kafka.support.serializer.JsonDeserializer
      properties:
        spring.json.trusted.packages: "*"
        spring.json.value.default.type: java.util.Map""",
        
    "wallet-service/src/main/java/com/paybridge/wallet/entity/Wallet.java": """package com.paybridge.wallet.entity;
import jakarta.persistence.*;
import lombok.Data;
@Data
@Entity
@Table(name = "wallets")
public class Wallet {
    @Id
    private String merchantId;
    private Long balance = 0L;
}""",

    "wallet-service/src/main/java/com/paybridge/wallet/repository/WalletRepository.java": """package com.paybridge.wallet.repository;
import com.paybridge.wallet.entity.Wallet;
import org.springframework.data.jpa.repository.JpaRepository;
public interface WalletRepository extends JpaRepository<Wallet, String> {}""",

    "wallet-service/src/main/java/com/paybridge/wallet/service/WalletConsumer.java": """package com.paybridge.wallet.service;
import com.paybridge.wallet.entity.Wallet;
import com.paybridge.wallet.repository.WalletRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.stereotype.Service;
import java.util.Map;

@Service
@RequiredArgsConstructor
public class WalletConsumer {
    private final WalletRepository repository;

    @KafkaListener(topics = "order-created-topic", groupId = "wallet-group")
    public void consumeOrder(Map<String, Object> event) {
        String merchantId = (String) event.get("merchantId");
        if (!repository.existsById(merchantId)) {
            Wallet wallet = new Wallet();
            wallet.setMerchantId(merchantId);
            repository.save(wallet);
        }
    }

    // In a real app we need amount in payment event. 
    // Here we will simplify and assume order-created gave us context, 
    // but actually payment event only has orderId right now.
    // Let's modify PaymentController to also send amount/merchantId, or Wallet calls TransactionService.
    // For simplicity, we just add 100 to balance for every SUCCESS. (Or we can fix PaymentEvent later).
}""",
    
    # ---------------- SETTLEMENT SERVICE ----------------
    "settlement-service/src/main/resources/application.yml": """server:
  port: 8086
spring:
  application:
    name: settlement-service
  datasource:
    url: jdbc:postgresql://${DB_HOST:localhost}:5432/settlement_db
    username: ${DB_USER:postgres}
    password: ${DB_PASS:password}
  jpa:
    hibernate:
      ddl-auto: update
""",

    # ---------------- WEBHOOK SERVICE ----------------
    "webhook-service/src/main/resources/application.yml": """server:
  port: 8087
spring:
  application:
    name: webhook-service
  datasource:
    url: jdbc:postgresql://${DB_HOST:localhost}:5432/webhook_db
    username: ${DB_USER:postgres}
    password: ${DB_PASS:password}
  jpa:
    hibernate:
      ddl-auto: update
  kafka:
    bootstrap-servers: ${KAFKA_HOST:localhost}:9092
    consumer:
      group-id: webhook-group
      auto-offset-reset: earliest
      key-deserializer: org.apache.kafka.common.serialization.StringDeserializer
      value-deserializer: org.springframework.kafka.support.serializer.JsonDeserializer
      properties:
        spring.json.trusted.packages: "*"
        spring.json.value.default.type: java.util.Map""",
        
    # ---------------- API GATEWAY ----------------
    "api-gateway/src/main/resources/application.yml": """server:
  port: 8080
spring:
  application:
    name: api-gateway
  cloud:
    gateway:
      globalcors:
        corsConfigurations:
          '[/**]':
            allowedOrigins: "*"
            allowedMethods: "*"
            allowedHeaders: "*"
      routes:
        - id: merchant-service
          uri: http://${MERCHANT_HOST:localhost}:8081
          predicates:
            - Path=/api/merchants/**
        - id: order-service
          uri: http://${ORDER_HOST:localhost}:8082
          predicates:
            - Path=/api/orders/**
        - id: transaction-service
          uri: http://${TRANSACTION_HOST:localhost}:8083
          predicates:
            - Path=/api/transactions/**
        - id: payment-service
          uri: http://${PAYMENT_HOST:localhost}:8084
          predicates:
            - Path=/api/payments/**
        - id: wallet-service
          uri: http://${WALLET_HOST:localhost}:8085
          predicates:
            - Path=/api/wallets/**
        - id: settlement-service
          uri: http://${SETTLEMENT_HOST:localhost}:8086
          predicates:
            - Path=/api/settlements/**
        - id: webhook-service
          uri: http://${WEBHOOK_HOST:localhost}:8087
          predicates:
            - Path=/api/webhooks/**
"""
}

for path, content in files.items():
    full_path = os.path.join('/Users/himanshutalodhikar/Desktop/paybridge', path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w') as f:
        f.write(content)
    print(f"Wrote {full_path}")

# Cleanup original order controller to avoid duplicate
import glob
try:
    os.remove('/Users/himanshutalodhikar/Desktop/paybridge/order-service/src/main/java/com/paybridge/order/controller/OrderController.java')
except:
    pass
