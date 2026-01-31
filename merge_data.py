import pandas as pd
import sqlite3
orders= pd.read_csv("orders.csv")
print(orders.head())
users=pd.read_json("users.json")
print(users.head())
conn=sqlite3.connect("restaurant.db")
cursor=conn.cursor()

with open("restaurants.sql","r") as f:
 sql_script=f.read()
cursor.executescript(sql_script)

restaurants=pd.read_sql_query("SELECT * From restaurants",conn)
print(restaurants.head())
orders_users=pd.merge(
     orders,
     users,
     on="user_id",
     how="left"
)

final_dataset =pd.merge(
     orders_users,
     restaurants,
     on="restaurant_id",
     how="left"
)
final_dataset.to_csv(
     "final_food_delivery_dataset.csv",
      index=False
)
     