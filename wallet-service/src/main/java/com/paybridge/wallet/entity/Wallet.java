package com.paybridge.wallet.entity;
import jakarta.persistence.*;
import lombok.Data;
@Data
@Entity
@Table(name = "wallets")
public class Wallet {
    @Id
    private String merchantId;
    private Long balance = 0L;
}