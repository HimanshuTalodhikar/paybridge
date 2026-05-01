package com.paybridge.order.dto;
import lombok.Data;
@Data
public class OrderCreatedEvent {
    private String orderId;
    private String merchantId;
    private Long amount;
    private String currency;
    private String receipt;
}