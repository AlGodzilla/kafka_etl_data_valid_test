"""
Query script to check the aggregated results in SQLite database.
"""

import sqlite3

def main():
    try:
        # Connect to SQLite database
        conn = sqlite3.connect('clickstream.db')
        cursor = conn.cursor()
        
        # Execute the query
        cursor.execute("""
            SELECT
                product_id,
                view_count
            FROM product_views
            ORDER BY view_count DESC;
        """)
        
        results = cursor.fetchall()
        
        print("=== Product View Counts ===")
        print("Product ID | View Count")
        print("-" * 25)
        
        for row in results:
            print(f"{row[0]:<10} | {row[1]}")
            
        if not results:
            print("No data found. Make sure the consumer has processed some messages.")
            
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    main()