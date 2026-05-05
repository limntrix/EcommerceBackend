import os

base_dir = "backend/src/main/java/com/ecommerce"
model_dir = os.path.join(base_dir, "model")
repo_dir = os.path.join(base_dir, "repository")

os.makedirs(model_dir, exist_ok=True)
os.makedirs(repo_dir, exist_ok=True)

models = {
    "Role.java": """package com.ecommerce.model;

public enum Role {
    USER, ADMIN
}
""",
    "User.java": """package com.ecommerce.model;

import jakarta.persistence.*;
import lombok.Data;

@Entity
@Table(name = "users")
@Data
public class User {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String name;
    
    @Column(unique = true)
    private String email;

    private String password;

    @Enumerated(EnumType.STRING)
    private Role role;
}
""",
    "Product.java": """package com.ecommerce.model;

import jakarta.persistence.*;
import lombok.Data;
import java.math.BigDecimal;

@Entity
@Data
public class Product {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String name;
    private String description;
    private BigDecimal price;
    private String category;
    private String imageUrl;
    private Integer stock;
}
""",
    "Order.java": """package com.ecommerce.model;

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
""",
    "OrderItem.java": """package com.ecommerce.model;

import jakarta.persistence.*;
import lombok.Data;
import java.math.BigDecimal;

@Entity
@Data
public class OrderItem {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne
    private Product product;

    private Integer quantity;
    private BigDecimal price;
}
"""
}

for name, content in models.items():
    with open(os.path.join(model_dir, name), "w") as f:
        f.write(content)

print("Models created.")
