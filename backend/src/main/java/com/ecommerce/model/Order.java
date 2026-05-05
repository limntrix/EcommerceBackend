package com.ecommerce.model;

import jakarta.persistence.*;
import lombok.Data;
import java.math.BigDecimal;
import java.util.List;

@Entity
@Table(name = "orders")
@Data
public class Order {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne
    private User user;

    private BigDecimal totalAmount;

    private String status; // PLACED, SHIPPED, DELIVERED, CANCELLED

    @OneToMany(cascade = CascadeType.ALL)
    private List<OrderItem> items;
}
