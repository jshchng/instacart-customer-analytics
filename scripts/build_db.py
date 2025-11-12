"""
Build SQLite database from raw Instacart CSV files
"""
import pandas as pd
import sqlite3
from pathlib import Path
import time
import sys

print("=" * 70)
print("BUILDING INSTACART ANALYTICS DATABASE")
print("=" * 70)

start = time.time()

# Define paths
project_root = Path(__file__).parent.parent
data_dir = project_root / 'data'
raw_dir = data_dir / 'raw'
db_path = data_dir / 'instacart_analytics.db'

# Create data directory if it doesn't exist
print("\nSetting up directories...")
data_dir.mkdir(parents=True, exist_ok=True)
print(f"   ✅ Data directory: {data_dir}")

# Check if raw data exists
if not raw_dir.exists():
    print(f"\nERROR: Raw data directory not found!")
    print(f"   Expected location: {raw_dir}")
    print(f"\nPlease download Instacart dataset from:")
    print(f"   https://www.kaggle.com/datasets/yasserh/instacart-online-grocery-basket-analysis-dataset")
    print(f"\n   Then extract files to: {raw_dir}/")
    print(f"   Required files:")
    print(f"      - orders.csv")
    print(f"      - order_products__prior.csv")
    print(f"      - order_products__train.csv")
    print(f"      - products.csv")
    print(f"      - departments.csv")
    print(f"      - aisles.csv")
    sys.exit(1)

# Check for required files
required_files = [
    'orders.csv',
    'order_products__prior.csv', 
    'order_products__train.csv',
    'products.csv',
    'departments.csv',
    'aisles.csv'
]

missing_files = [f for f in required_files if not (raw_dir / f).exists()]
if missing_files:
    print(f"\nERROR: Missing required data files:")
    for f in missing_files:
        print(f"   - {f}")
    print(f"\nDownload from: https://www.kaggle.com/datasets/yasserh/instacart-online-grocery-basket-analysis-dataset")
    sys.exit(1)

print(f"   All required files found")

# Create database connection
print(f"\nCreating database: {db_path}")
try:
    conn = sqlite3.connect(db_path)
    print(f"   Database connection established")
except Exception as e:
    print(f"\nERROR: Could not create database")
    print(f"   Error: {e}")
    sys.exit(1)

# Data type optimization
dtype_orders = {
    'order_id': 'int32',
    'user_id': 'int32',
    'eval_set': 'category',
    'order_number': 'int16',
    'order_dow': 'int8',
    'order_hour_of_day': 'int8',
    'days_since_prior_order': 'float32'
}

try:
    # Load dimension tables
    print("\nLoading dimension tables...")
    
    departments = pd.read_csv(raw_dir / 'departments.csv')
    departments.to_sql('departments', conn, if_exists='replace', index=False)
    print(f"   Departments: {len(departments):,} rows")

    aisles = pd.read_csv(raw_dir / 'aisles.csv')
    aisles.to_sql('aisles', conn, if_exists='replace', index=False)
    print(f"   Aisles: {len(aisles):,} rows")

    products = pd.read_csv(raw_dir / 'products.csv')
    products.to_sql('products', conn, if_exists='replace', index=False)
    print(f"   Products: {len(products):,} rows")

    # Load orders (large table)
    print("\nLoading orders...")
    orders = pd.read_csv(raw_dir / 'orders.csv', dtype=dtype_orders)
    orders.to_sql('orders', conn, if_exists='replace', index=False, chunksize=50000)
    print(f"   Orders: {len(orders):,} rows")
    
    # Clean up memory
    del orders

    # Load order products (largest table)
    print("\nLoading order products (this may take 3-5 minutes)...")
    
    print("   Loading prior orders...")
    order_products_prior = pd.read_csv(raw_dir / 'order_products__prior.csv')
    print(f"      Prior: {len(order_products_prior):,} rows")
    
    print("   Loading train orders...")
    order_products_train = pd.read_csv(raw_dir / 'order_products__train.csv')
    print(f"      Train: {len(order_products_train):,} rows")
    
    print("   Combining and loading into database...")
    order_products = pd.concat([order_products_prior, order_products_train], ignore_index=True)
    order_products.to_sql('order_products', conn, if_exists='replace', index=False, chunksize=100000)
    print(f"   Order Products: {len(order_products):,} rows")
    
    # Clean up memory
    del order_products_prior, order_products_train, order_products

    # Create indexes
    print("\nCreating indexes for query performance...")
    indexes = [
        "CREATE INDEX IF NOT EXISTS idx_orders_user ON orders(user_id)",
        "CREATE INDEX IF NOT EXISTS idx_orders_dow ON orders(order_dow)",
        "CREATE INDEX IF NOT EXISTS idx_orders_hour ON orders(order_hour_of_day)",
        "CREATE INDEX IF NOT EXISTS idx_orders_eval ON orders(eval_set)",
        "CREATE INDEX IF NOT EXISTS idx_order_products_order ON order_products(order_id)",
        "CREATE INDEX IF NOT EXISTS idx_order_products_product ON order_products(product_id)",
        "CREATE INDEX IF NOT EXISTS idx_order_products_reorder ON order_products(reordered)",
        "CREATE INDEX IF NOT EXISTS idx_products_dept ON products(department_id)",
        "CREATE INDEX IF NOT EXISTS idx_products_aisle ON products(aisle_id)",
    ]

    for idx_sql in indexes:
        conn.execute(idx_sql)
        idx_name = idx_sql.split()[5]  # Extract index name
        print(f"   ✅ {idx_name}")

    # Create analytical view
    print("\nCreating analytical views...")
    conn.execute("""
    CREATE VIEW IF NOT EXISTS vw_order_products_full AS
    SELECT 
        op.*,
        o.user_id,
        o.order_number,
        o.order_dow,
        o.order_hour_of_day,
        o.days_since_prior_order,
        o.eval_set,
        p.product_name,
        p.aisle_id,
        p.department_id,
        a.aisle,
        d.department
    FROM order_products op
    JOIN orders o ON op.order_id = o.order_id
    JOIN products p ON op.product_id = p.product_id
    JOIN aisles a ON p.aisle_id = a.aisle_id
    JOIN departments d ON p.department_id = d.department_id
    """)
    print("   ✅ vw_order_products_full")

    # Commit changes
    conn.commit()
    
    # Get database stats
    cursor = conn.cursor()
    
    print("\nVerifying database integrity...")
    
    # Count records in each table
    tables = ['departments', 'aisles', 'products', 'orders', 'order_products']
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        print(f"   {table}: {count:,} rows")
    
    # Test the view
    cursor.execute("SELECT COUNT(*) FROM vw_order_products_full")
    view_count = cursor.fetchone()[0]
    print(f"   vw_order_products_full: {view_count:,} rows")

except Exception as e:
    print(f"\nERROR during database build:")
    print(f"   {e}")
    import traceback
    traceback.print_exc()
    conn.close()
    sys.exit(1)

finally:
    conn.close()

# Get final database size
elapsed = time.time() - start
db_size_mb = db_path.stat().st_size / 1024**2

print("\n" + "=" * 70)
print("✅ DATABASE BUILD COMPLETE")
print("=" * 70)
print(f"Location: {db_path}")
print(f"Size: {db_size_mb:.1f} MB")
print(f"Build time: {elapsed/60:.1f} minutes")
print(f"\nNext Steps:")
print(f"   1. Run notebooks in order: 01_initial_eda.ipynb → 04_predictive_modeling.ipynb")
print(f"   2. Query database using: conn = sqlite3.connect('{db_path}')")
print("\nReady for analysis")