package com.paybridge.wallet.repository;
import com.paybridge.wallet.entity.Wallet;
import org.springframework.data.jpa.repository.JpaRepository;
public interface WalletRepository extends JpaRepository<Wallet, String> {}