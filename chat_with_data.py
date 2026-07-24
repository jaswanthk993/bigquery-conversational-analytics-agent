"""
NL-to-SQL conversational layer: recognises a handful of business
questions and answers them with generated SQL + results, the same
shape as a published BigQuery Data Agent answering analysts in
BigQuery Studio, Antigravity IDE, or Data Studio.
"""
import sqlite3
import sys
from seed import DB
from seed_analytics import seed_analytics


def answer(question: str):
    q = question.lower()
    con = sqlite3.connect(DB)

    if "allergen" in q and ("top" in q or "most popular" in q) is False and "does" in q:
        sql = """
            SELECT p.product_name, a.allergen_name
            FROM consistsof c
            INNER JOIN product p ON c.product_id = p.product_id
            INNER JOIN ingredient i ON c.ingredient_id = i.ingredient_id
            LEFT JOIN containsallergen ca ON i.ingredient_id = ca.ingredient_id
            LEFT JOIN allergen a ON ca.allergen_name = a.allergen_name
            WHERE a.allergen_name IS NOT NULL
        """
        rows = con.execute(sql).fetchall()
        con.close()
        return sql.strip(), rows

    if "top" in q and "allerg" in q:
        allergy = "Dairy" if "dairy" in q else ("Soy" if "soy" in q else "Dairy")
        sql = """
            SELECT p.product_name, SUM(oi.quantity) AS total_qty
            FROM order_items oi
            INNER JOIN orders o ON oi.order_id = o.order_id
            INNER JOIN customer_allergen_data cad ON o.customer_id = cad.customer_id
            INNER JOIN product p ON oi.product_id = p.product_id
            WHERE cad.allergen_name = ?
            GROUP BY p.product_name
            ORDER BY total_qty DESC
            LIMIT 5
        """
        rows = con.execute(sql, (allergy,)).fetchall()
        con.close()
        return sql.strip(), rows

    con.close()
    return None, []


if __name__ == "__main__":
    seed_analytics()
    question = " ".join(sys.argv[1:]) or "top 5 products bought by customers with a dairy allergy"
    print(f"Q: {question}\n")
    sql, rows = answer(question)
    if sql:
        print("Generated SQL:\n" + sql + "\n")
    print("Result:")
    for row in rows:
        print(row)
