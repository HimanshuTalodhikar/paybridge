package com.paybridge.transaction.repository;
import com.paybridge.transaction.entity.Transaction;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
import java.util.UUID;
import java.util.List;
public interface TransactionRepository extends JpaRepository<Transaction, UUID> {
    Optional<Transaction> findByOrderId(String orderId);
    List<Transaction> findByMerchantId(String merchantId);
}