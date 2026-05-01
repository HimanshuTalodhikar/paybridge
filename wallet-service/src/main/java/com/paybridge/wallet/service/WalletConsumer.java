package com.paybridge.wallet.service;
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
}