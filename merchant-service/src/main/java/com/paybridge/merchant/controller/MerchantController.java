package com.paybridge.merchant.controller;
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
}