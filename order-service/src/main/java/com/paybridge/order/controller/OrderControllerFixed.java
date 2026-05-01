package com.paybridge.order.controller;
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
            ResponseEntity<Map> response = restTemplate.exchange("http://localhost:8081/api/merchants/validate", HttpMethod.GET, entity, Map.class);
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
            e.printStackTrace();
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body("Error creating order: " + e.getMessage());
        }
        return ResponseEntity.status(HttpStatus.UNAUTHORIZED).build();
    }
}