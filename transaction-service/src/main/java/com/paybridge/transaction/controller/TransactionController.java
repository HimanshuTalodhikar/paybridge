package com.paybridge.transaction.controller;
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
}