import duckdb
con = duckdb.connect()
con.execute("CREATE TABLE customers(id INT, name TEXT, country TEXT)")
con.execute("INSERT INTO customers VALUES (1,'Mara','US'),(2,'Ito','JP'),(3,'Lena','US')")
con.execute("CREATE TABLE orders(id INT, customer_id INT, amount DECIMAL(8,2))")
con.execute("INSERT INTO orders VALUES (10,1,50),(11,1,20),(12,2,99)")  # note: customer 3 has none


#left join will include customers with no orders, inner join will not
# print(con.execute("""
#     SELECT c.name, COUNT(o.id) AS n_orders, COALESCE(SUM(o.amount),0) AS spent
#     FROM customers c
#     LEFT JOIN orders o ON o.customer_id = c.id
#     GROUP BY c.name ORDER BY spent DESC
# """).fetchall())

#inner join will only include customers with orders
# print(con.execute("""
#     SELECT c.name, COUNT(o.id) AS n_orders, COALESCE(SUM(o.amount),0) AS spent
#     FROM customers c
#     INNER JOIN orders o ON o.customer_id = c.id
#     GROUP BY c.name ORDER BY spent DESC
# """).fetchall())


# print(con.execute("""
#     SELECT id, customer_id, amount FROM (
#       SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY id DESC) AS rn
#       FROM orders
#     ) WHERE rn = 1
# """).fetchall())


print(con.execute("""
    SELECT id, customer_id, amount
    FROM (
        SELECT *,
               DENSE_RANK() OVER (ORDER BY amount DESC) AS rnk
        FROM orders
    )
    WHERE rnk = 2
""").fetchall())