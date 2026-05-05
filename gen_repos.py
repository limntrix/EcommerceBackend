import os

base_dir = "backend/src/main/java/com/ecommerce"
repo_dir = os.path.join(base_dir, "repository")
service_dir = os.path.join(base_dir, "service")
controller_dir = os.path.join(base_dir, "controller")
dto_dir = os.path.join(base_dir, "dto")

os.makedirs(repo_dir, exist_ok=True)
os.makedirs(service_dir, exist_ok=True)
os.makedirs(controller_dir, exist_ok=True)
os.makedirs(dto_dir, exist_ok=True)

repos = {
    "UserRepository.java": """package com.ecommerce.repository;
import com.ecommerce.model.User;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;

public interface UserRepository extends JpaRepository<User, Long> {
    Optional<User> findByEmail(String email);
}
""",
    "ProductRepository.java": """package com.ecommerce.repository;
import com.ecommerce.model.Product;
import org.springframework.data.jpa.repository.JpaRepository;

public interface ProductRepository extends JpaRepository<Product, Long> {
}
""",
    "OrderRepository.java": """package com.ecommerce.repository;
import com.ecommerce.model.Order;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface OrderRepository extends JpaRepository<Order, Long> {
    List<Order> findByUserId(Long userId);
}
"""
}

dtos = {
    "AuthRequest.java": """package com.ecommerce.dto;
import lombok.Data;

@Data
public class AuthRequest {
    private String email;
    private String password;
}
""",
    "AuthResponse.java": """package com.ecommerce.dto;
import lombok.Data;
import lombok.AllArgsConstructor;

@Data
@AllArgsConstructor
public class AuthResponse {
    private String token;
    private String role;
}
""",
    "RegisterRequest.java": """package com.ecommerce.dto;
import lombok.Data;

@Data
public class RegisterRequest {
    private String name;
    private String email;
    private String password;
}
"""
}

for name, content in repos.items():
    with open(os.path.join(repo_dir, name), "w") as f:
        f.write(content)

for name, content in dtos.items():
    with open(os.path.join(dto_dir, name), "w") as f:
        f.write(content)

print("Repos and DTOs created.")
