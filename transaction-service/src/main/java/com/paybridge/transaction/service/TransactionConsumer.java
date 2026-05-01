package com.paybridge.transaction.service;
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
}