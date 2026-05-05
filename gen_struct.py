import os

base_dir = "backend/src/main/java/com/ecommerce"
dirs = ["config", "model", "repository", "service", "controller", "dto", "exception", "security"]

for d in dirs:
    os.makedirs(os.path.join(base_dir, d), exist_ok=True)

# Generate application.properties
props_dir = "backend/src/main/resources"
os.makedirs(props_dir, exist_ok=True)
with open(os.path.join(props_dir, "application.properties"), "w") as f:
    f.write("""spring.application.name=ecommerce
spring.datasource.url=jdbc:mysql://localhost:3306/ecommerce_db?createDatabaseIfNotExist=true
spring.datasource.username=root
spring.datasource.password=root
spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=true
spring.jpa.properties.hibernate.format_sql=true
jwt.secret=943284982349832894892384982398489234892384982394892384
jwt.expiration=86400000
""")

print("Directories and properties created")
