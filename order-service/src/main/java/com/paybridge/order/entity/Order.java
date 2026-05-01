package com.paybridge.order.entity;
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
}