"""
Advanced Examples: Real-world scenarios
Demonstrates practical patterns and best practices
"""

from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime, timedelta
import json

Base = declarative_base()


# ============================================================================
# Example 1: E-Commerce Database with SQLAlchemy
# ============================================================================

class Product(Base):
    """Product model"""
    __tablename__ = 'products'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    stock = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.now)
    
    def __repr__(self):
        return f"<Product(id={self.id}, name='{self.name}', price=${self.price}, stock={self.stock})>"
    
    def is_in_stock(self):
        return self.stock > 0
    
    def apply_discount(self, percentage):
        """Apply discount to product"""
        discount = self.price * (percentage / 100)
        return self.price - discount


class ECommerceExample:
    """E-Commerce database example"""
    
    def __init__(self):
        self.engine = create_engine('sqlite:///ecommerce.db', echo=False)
        Base.metadata.create_all(self.engine)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()
    
    def add_product(self, name, price, stock):
        """Add a product"""
        product = Product(name=name, price=price, stock=stock)
        self.session.add(product)
        self.session.commit()
        return product
    
    def get_products_by_price_range(self, min_price, max_price):
        """Get products within price range"""
        return self.session.query(Product).filter(
            Product.price.between(min_price, max_price)
        ).all()
    
    def get_low_stock_products(self, threshold=10):
        """Get products with low stock"""
        return self.session.query(Product).filter(
            Product.stock < threshold
        ).all()
    
    def update_stock(self, product_id, quantity):
        """Update product stock"""
        product = self.session.query(Product).filter_by(id=product_id).first()
        if product:
            product.stock = quantity
            self.session.commit()
    
    def get_products_summary(self):
        """Get summary statistics"""
        products = self.session.query(Product).all()
        if not products:
            return {}
        
        prices = [p.price for p in products]
        return {
            'total_products': len(products),
            'total_value': sum(p.price * p.stock for p in products),
            'avg_price': sum(prices) / len(prices),
            'in_stock': sum(1 for p in products if p.is_in_stock())
        }
    
    def close(self):
        self.session.close()


# ============================================================================
# Example 2: Data Validation & Error Handling
# ============================================================================

class DataValidator:
    """Validator for database operations"""
    
    @staticmethod
    def validate_email(email):
        """Validate email format"""
        return '@' in email and '.' in email.split('@')[1]
    
    @staticmethod
    def validate_price(price):
        """Validate price is positive"""
        return price > 0
    
    @staticmethod
    def validate_name(name, min_length=2):
        """Validate name length"""
        return len(name.strip()) >= min_length
    
    @classmethod
    def validate_product(cls, name, price, stock):
        """Validate product data"""
        errors = []
        
        if not cls.validate_name(name):
            errors.append("Product name must be at least 2 characters")
        
        if not cls.validate_price(price):
            errors.append("Price must be positive")
        
        if stock < 0:
            errors.append("Stock cannot be negative")
        
        return len(errors) == 0, errors


# ============================================================================
# Example 3: Query Optimization Tips
# ============================================================================

class QueryOptimization:
    """Examples of query optimization patterns"""
    
    @staticmethod
    def inefficient_query(session):
        """INEFFICIENT: N+1 query problem"""
        products = session.query(Product).all()
        # This causes N additional queries!
        total = sum(p.stock for p in products)
        return total
    
    @staticmethod
    def optimized_query(session):
        """OPTIMIZED: Use database aggregation"""
        from sqlalchemy import func
        total = session.query(func.sum(Product.stock)).scalar()
        return total or 0
    
    @staticmethod
    def batch_operations(session, updates):
        """Batch multiple updates efficiently"""
        for product_id, new_price in updates.items():
            session.query(Product).filter_by(id=product_id).update(
                {'price': new_price}
            )
        session.commit()


# ============================================================================
# Example 4: Data Export/Import
# ============================================================================

class DataExport:
    """Export database to various formats"""
    
    @staticmethod
    def to_json(products):
        """Export products to JSON"""
        data = []
        for product in products:
            data.append({
                'id': product.id,
                'name': product.name,
                'price': product.price,
                'stock': product.stock,
                'created_at': product.created_at.isoformat()
            })
        return json.dumps(data, indent=2)
    
    @staticmethod
    def to_csv(products):
        """Export products to CSV"""
        import csv
        from io import StringIO
        
        output = StringIO()
        writer = csv.writer(output)
        writer.writerow(['ID', 'Name', 'Price', 'Stock', 'Created At'])
        
        for product in products:
            writer.writerow([
                product.id,
                product.name,
                product.price,
                product.stock,
                product.created_at.strftime('%Y-%m-%d %H:%M:%S')
            ])
        
        return output.getvalue()
    
    @staticmethod
    def to_dict(products):
        """Export products to dictionary list"""
        return [
            {
                'id': p.id,
                'name': p.name,
                'price': p.price,
                'stock': p.stock
            }
            for p in products
        ]


# ============================================================================
# Main Demonstration
# ============================================================================

def main():
    print("="*70)
    print("ADVANCED DATABASE EXAMPLES")
    print("="*70)
    
    # E-Commerce Example
    print("\n1. E-COMMERCE DATABASE EXAMPLE")
    print("-"*70)
    
    ecom = ECommerceExample()
    
    # Add products
    print("\nAdding products...")
    products_data = [
        ("Laptop", 999.99, 5),
        ("Mouse", 29.99, 50),
        ("Keyboard", 79.99, 30),
        ("Monitor", 299.99, 8),
        ("USB Cable", 9.99, 2),
    ]
    
    for name, price, stock in products_data:
        ecom.add_product(name, price, stock)
    print(f"✓ Added {len(products_data)} products")
    
    # Display all products
    print("\nAll Products:")
    products = ecom.session.query(Product).all()
    for product in products:
        print(f"  {product}")
    
    # Price range query
    print("\nProducts between $50-$400:")
    range_products = ecom.get_products_by_price_range(50, 400)
    for product in range_products:
        print(f"  ${product.price}: {product.name}")
    
    # Low stock products
    print("\nLow stock products (< 10):")
    low_stock = ecom.get_low_stock_products(10)
    for product in low_stock:
        print(f"  {product.name}: {product.stock} units")
    
    # Summary statistics
    print("\nSummary Statistics:")
    summary = ecom.get_products_summary()
    for key, value in summary.items():
        if key == 'total_value':
            print(f"  {key}: ${value:.2f}")
        elif key == 'avg_price':
            print(f"  {key}: ${value:.2f}")
        else:
            print(f"  {key}: {value}")
    
    # Data Validation Example
    print("\n2. DATA VALIDATION EXAMPLE")
    print("-"*70)
    
    test_cases = [
        ("New Product", 99.99, 10),
        ("", 50.00, 5),
        ("Invalid Product", -10.00, 5),
        ("Test", 75.00, -5),
    ]
    
    for name, price, stock in test_cases:
        valid, errors = DataValidator.validate_product(name, price, stock)
        status = "✓ Valid" if valid else "✗ Invalid"
        print(f"\n{status}: {name or '(empty name)'}")
        if errors:
            for error in errors:
                print(f"  - {error}")
    
    # Data Export Example
    print("\n3. DATA EXPORT EXAMPLE")
    print("-"*70)
    
    print("\nJSON Export (first 2 products):")
    json_data = DataExport.to_json(products[:2])
    print(json_data[:200] + "...")
    
    print("\nCSV Export (first 2 products):")
    csv_data = DataExport.to_csv(products[:2])
    print(csv_data)
    
    # Query Optimization
    print("4. QUERY OPTIMIZATION")
    print("-"*70)
    print(f"\nTotal stock (optimized): {QueryOptimization.optimized_query(ecom.session)}")
    
    # Discount calculation
    print("\n5. BUSINESS LOGIC EXAMPLE")
    print("-"*70)
    print("\nProducts with 20% discount:")
    for product in products[:3]:
        discounted_price = product.apply_discount(20)
        savings = product.price - discounted_price
        print(f"  {product.name}: ${product.price:.2f} → ${discounted_price:.2f} (save ${savings:.2f})")
    
    ecom.close()
    
    print("\n" + "="*70)
    print("Advanced examples completed!")
    print("="*70)


if __name__ == "__main__":
    main()
