package com.paybridge.payment.controller;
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
}