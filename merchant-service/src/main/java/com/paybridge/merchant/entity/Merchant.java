package com.paybridge.merchant.entity;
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
}