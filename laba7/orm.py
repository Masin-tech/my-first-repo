from tempfile import mkdtemp
from sqlalchemy import Column, ForeignKey, Integer, Numeric, String, create_engine
from sqlalchemy.orm import Session, declarative_base, relationship

Base = declarative_base()

class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    products = relationship("Product", back_populates="category", cascade="all, delete")

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    category = relationship("Category", back_populates="products")

def create_category(session, name):
    category = Category(name = name)
    session.add(category)
    session.commit()
    return category
def create_product(session, name, price, category):
    product = Product(name=name, price=price, category=category)
    session.add(product)
    session.commit()
    return product
def get_products(session, category):
    return session.query(Product).filter_by(category_id=category.id).order_by(Product.id).all()
def change_category(session, product, category):
    product.category = category
    session.commit()
def delete_category(session, category):
    session.delete(category)
    session.commit()
def show_tables(session, title, step):
    print("\n" + title)
    print("categories: id | name")
    for category in session.query(Category).order_by(Category.id):
        print(category.id, category.name, sep=" | ")
    print("products: id | name | price | category_id")
    for product in session.query(Product).order_by(Product.id):
        print(product.id, product.name, product.price, product.category_id, sep=" | ")
    if step:
        input("Нажми Enter для продолжения...")
def demo(engine, step=False):
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        fruit = create_category(session, "фрукты")
        sale = create_category(session, "акция")
        create_product(session, "яблоко", 80, fruit)
        kiwi = create_product(session, "киви", 120, fruit)
        create_product(session, "виноград", 150, fruit)
        show_tables(session, "1. создание категорий и товаров", step)
        print("\n2. товары в категории фрукты")
        for product in get_products(session, fruit):
            print(product.name, product.price)
        change_category(session, kiwi, sale)
        show_tables(session, "3. перенос киви в категорию акция", step)
        delete_category(session, fruit)
        show_tables(session, "4. удаление категории фрукты", False)

if __name__ == "__main__":
    import sys
    if "--sqlite" in sys.argv:
        demo(create_engine("sqlite://"), "--step" in sys.argv)
    else:
        from pgserver import get_server
        server = get_server(mkdtemp(dir="/tmp"), cleanup_mode="delete")
        engine = create_engine(server.get_uri())
        try:
            demo(engine, "--step" in sys.argv)
        finally:
            engine.dispose()
            server.cleanup()
